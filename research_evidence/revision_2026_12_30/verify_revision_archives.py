"""Verify the author's original ZIPs and regenerate primary result tables without fitting."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
import pandas as pd
import torch


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Archive:
    def __init__(self, path, entry):
        assert path.stat().st_size == entry['bytes']
        with path.open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == entry['sha256']
        self.z = zipfile.ZipFile(path)
        assert self.z.testzip() is None
        self.names = {n.replace('\\', '/'): n for n in self.z.namelist()}
        self.root = path.stem + '/'

    def read(self, path):
        return self.z.read(self.names[self.root + path])

    def json(self, path):
        return json.loads(self.read(path))

    def csv(self, path):
        return pd.read_csv(io.BytesIO(self.read(path)))

    def records(self):
        return sorted(n[len(self.root):] for n in self.names if n.endswith('/completed.json'))

    def tensor(self, path):
        return torch.load(io.BytesIO(self.read(path)), map_location='cpu', weights_only=True)


def al_records(z):
    rows, curves, fingerprints, results = [], [], {}, {}
    for p in z.records():
        r = z.json(p)
        a = r['audit']
        root = p.rsplit('/', 1)[0] + '/'
        key = (r['dataset'], r['method'], r['seed'])
        assert key not in results
        for kind in ('metrics', 'masks'):
            assert digest(z.read(root + a[kind + '_path'])) == a[kind + '_sha256']
        m = z.tensor(root + a['metrics_path'])
        masks = z.tensor(root + a['masks_path'])
        assert list(m['acquisition_step'][0]) == list(range(21))
        ids = [torch.as_tensor(v).flatten().tolist() for v in m['acquired_idxs'][0]]
        assert ids == a['acquired'] and len(ids[0]) and all(len(x) == 1 for x in ids[1:])
        flat = sum(ids, [])
        assert len(flat) == len(set(flat))
        keys = ('mask_train', 'mask_val', 'mask_test', 'mask_train_pool')
        masks = {k: torch.as_tensor(masks[k]).bool().flatten() for k in keys}
        assert torch.stack(list(masks.values())).sum(0).eq(1).all()
        assert set(torch.where(masks['mask_train'])[0].tolist()) == set(flat)
        fp = {k: digest(masks[k].numpy().tobytes()) for k in ('mask_val', 'mask_test')}
        fp['initial'] = sorted(ids[0])
        assert fp == a['fingerprint'] == fingerprints.setdefault((key[0], key[2]), fp)
        actual, best = m['training_epochs'][0], m['best_epoch'][0]
        assert actual == a['training_epochs'] and best == a['best_epochs']
        assert len(actual) == 21 and all(1 <= b <= n <= 300 for n, b in zip(actual, best))
        for phase in ('train', 'val'):
            for v, n in zip(m[f'epoch_history/loss/{phase}'][0], actual, strict=True):
                assert len(v) == n and torch.isfinite(torch.as_tensor(v)).all()
        vals = []
        for metric in ('macro_f1/test', 'accuracy/test'):
            v = np.asarray(m[metric][0], dtype=float)
            assert len(v) == 21 and np.isfinite(v).all() and ((v >= 0) & (v <= 1)).all()
            assert np.allclose(v, a['curves'][metric], atol=1e-8, rtol=0)
            vals.extend([100 * (v[:-1] + v[1:]).mean() / 2, 100 * v[-1]])
            curves.extend((*key, metric, i, 100*x) for i, x in enumerate(v))
        rows.append((*key, *vals))
        results[key] = r
    df = pd.DataFrame(rows, columns=['dataset', 'method', 'seed', 'macro_f1_aulc', 'macro_f1_final', 'accuracy_aulc', 'accuracy_final'])
    return results, df, pd.DataFrame(curves, columns=['dataset','method','seed','metric','step','pct'])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archives', type=Path)
    p.add_argument('--evidence', type=Path, default=Path(__file__).resolve().parent)
    p.add_argument('--out', type=Path, default=Path('results_revision_verified'))
    a = p.parse_args()
    manifest = json.loads((a.evidence/'source_archives.json').read_text(encoding='utf-8'))
    archives = {e['name']: Archive(a.archives/e['name'], e) for e in manifest['files']}
    original = archives['results_matched_revision.zip']
    timing = archives['results_matched_timing_revision.zip']
    gnn = archives['results_gnn_revision.zip']
    runs, per_seed, curves = al_records(original)
    reruns, _, _ = al_records(timing)
    assert len(runs) == 150 and len(reruns) == 3 and len(curves) == 6300
    for k, r in reruns.items():
        assert r['estimated_suspended_seconds'] <= 2
        assert all(r['audit'][x] == runs[k]['audit'][x] for x in ('fingerprint','acquired','curves','training_epochs','best_epochs'))
    for d in ('cora_ml', 'citeseer'):
        for s in range(42, 47):
            x, y = runs[d,'h1_coverage',s]['audit'], runs[d,'degree_coverage',s]['audit']
            assert x['acquired'] == y['acquired'] and x['curves'] == y['curves']
    committed = pd.read_csv(a.evidence/'active_per_seed.csv')
    key = ['dataset','method','seed']
    merged = per_seed.merge(committed, on=key, validate='one_to_one')
    assert len(merged) == 150
    for col in per_seed.columns[3:]:
        assert np.allclose(merged[col+'_x'], merged[col+'_y'], atol=5.1e-7, rtol=0)
    reg, splits = [], {}
    for p in gnn.records():
        prefix = p.rsplit('/', 1)[0] + '/'
        r = gnn.json(p)
        for name, expected in r['hashes'].items():
            assert digest(gnn.read(prefix+name)) == expected
        seed, arm = prefix.split('/')[:2]
        seed = int(seed.split('_')[1])
        split = gnn.json(prefix+'splits.json')
        sets = [set(split[k]) for k in ('train','val','test')]
        assert len(set.union(*sets)) == sum(map(len, sets)) == 600
        assert splits.setdefault(seed, sets) == sets
        pred = gnn.csv(prefix+'predictions.csv')
        assert set(pred.id) == sets[2] and len(pred) == len(sets[2])
        hist = gnn.csv(prefix+'epoch_history.csv')
        assert list(hist.epoch) == list(range(1,201))
        assert hist.loc[hist.val_mse_standardized.idxmin(),'epoch'] == gnn.json(prefix+'settings.json')['best_epoch']
        for target in ('diameter','spectral_radius'):
            y = pred[target]
            for model,col in [('echo_gcn' if arm=='plain' else 'echo_gcn_entropy','gnn_'+target),('rf_multioutput','rf_'+target)]:
                if arm=='entropy' and model=='rf_multioutput':
                    continue
                yh = pred[col]
                reg.append((seed,model,target,np.mean(abs(y-yh)),1-((y-yh)**2).sum()/((y-y.mean())**2).sum()))
    reg = pd.DataFrame(reg,columns=['seed','model','target','mae','r2'])
    c = reg.merge(pd.read_csv(a.evidence/'regression_per_seed.csv'),on=['seed','model','target'],validate='one_to_one')
    assert len(c) == 30
    for k in ('mae','r2'):
        assert np.allclose(c[k+'_x'],c[k+'_y'],atol=5.1e-9,rtol=0)
    bt = timing.csv('selection_timing_per_repeat.csv')
    assert len(bt)==360 and bt.eligible.all() and bt.sequence_match.all()
    assert not bt.duplicated(['dataset','method','seed','repeat']).any()
    assert (bt.estimated_suspended_seconds<=2).all()
    for kind in ('wall','cpu'):
        assert np.allclose(bt[f'cold_{kind}_ms']+bt[f'warm_total_{kind}_ms'],bt[f'total_{kind}_ms'])
    a.out.mkdir(parents=True,exist_ok=True)
    per_seed.to_csv(a.out/'active_per_seed_full_precision.csv',index=False)
    curves.to_csv(a.out/'learning_curves_per_seed.csv',index=False)
    reg.to_csv(a.out/'regression_per_seed_full_precision.csv',index=False)
    bt.to_csv(a.out/'selection_timing_per_repeat.csv',index=False)
    print('Verified original archive hashes, 150 AL runs, 3 matching reruns, 10 regression runs and 360 timing records.')


if __name__ == '__main__':
    main()
