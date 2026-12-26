"""CPU graph regression using the vendored ECHO GCN, on our existing graph6 data.
No external dataset download. One fixed seed; a demonstration, not paper reproduction.
"""
import argparse
import copy
import csv
import hashlib
import json
from pathlib import Path
import time
import networkx as nx
import numpy as np
import sklearn
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GroupShuffleSplit
from graph_properties.dataset_io import load_dataset

TARGETS = ('diameter', 'spectral_radius')
BASE = ('n', 'm', 'degree_std', 'degree_max', 'clustering')


def split_rows(rows, limit):
    # Balanced prefix because families cycle; same seed and groups across all arms.
    rows = rows[:limit] if limit else rows
    if len(rows) < 60:
        raise ValueError('at least 60 graphs required')
    graphs = [nx.from_graph6_bytes(r['graph6'].encode('ascii')) for r in rows]
    groups = [nx.weisfeiler_lehman_graph_hash(g) for g in graphs]
    rest, test = next(GroupShuffleSplit(n_splits=1, test_size=.2, random_state=42).split(rows, groups=groups))
    train, val = next(GroupShuffleSplit(n_splits=1, test_size=.2, random_state=42).split(rest, groups=[groups[i] for i in rest]))
    splits = {'train': rest[train], 'val': rest[val], 'test': test}
    sets = [set(groups[i] for i in ids) for ids in splits.values()]
    if any(a & b for i, a in enumerate(sets) for b in sets[i+1:]):
        raise AssertionError('WL group leakage')
    return rows, graphs, splits


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--limit', type=int, default=600, help='0 uses all rows')
    p.add_argument('--epochs', type=int, default=15)
    p.add_argument('--prepare-only', action='store_true')
    a = p.parse_args()
    if a.limit < 0 or a.epochs < 1:
        p.error('invalid limit or epochs')
    if a.out.exists():
        p.error('output exists; use a new directory')
    if not a.prepare_only:
        import torch
        import torch_geometric
        from torch_geometric.data import Data
        from torch_geometric.loader import DataLoader
        from third_party.echo.PyG_implementation.echo_benchmark_example import GCN
    rows, graphs, splits = split_rows(load_dataset(a.input), a.limit)
    a.out.mkdir(parents=True, exist_ok=False)
    settings = dict(input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(), seed=42,
                    limit=a.limit, epochs=a.epochs, networkx=nx.__version__, sklearn=sklearn.__version__,
                    numpy=np.__version__, hidden=32, layers=3, batch_size=32, lr=.001,
                    node_inputs=['constant', 'degree/100'], status='prepared')
    (a.out / 'settings.json').write_text(json.dumps(settings, indent=2), encoding='utf-8')
    (a.out / 'splits.json').write_text(json.dumps({k: [rows[i]['id'] for i in v] for k, v in splits.items()}, indent=2), encoding='utf-8')
    print({k: len(v) for k, v in splits.items()}, flush=True)
    if a.prepare_only:
        return
    torch.manual_seed(42)
    torch.set_num_threads(2)
    y = np.array([[r[k] for k in TARGETS] for r in rows], dtype=np.float64)
    tr, va, te = (splits[k] for k in ('train', 'val', 'test'))
    mu, sd = y[tr].mean(axis=0), y[tr].std(axis=0)
    sd = np.where(sd > 0, sd, 1.)
    items = []
    for i, g in enumerate(graphs):
        edges = [(u, v) for u, v in g.edges()] + [(v, u) for u, v in g.edges()]
        edge_index = torch.tensor(edges, dtype=torch.long).reshape(-1, 2).t().contiguous()
        x = torch.tensor([[1., g.degree(v)/100.] for v in range(len(g))], dtype=torch.float32)
        items.append(Data(x=x, edge_index=edge_index, y=torch.tensor((y[i]-mu)/sd, dtype=torch.float32).reshape(1, 2)))
    loaders = {k: DataLoader([items[i] for i in v], batch_size=32, shuffle=k=='train',
                             generator=torch.Generator().manual_seed(42)) for k, v in splits.items()}
    model = GCN(input_dim=2, hidden_dim=32, output_dim=2, num_layers=3, node_level_task=False)
    optimizer = torch.optim.Adam(model.parameters(), lr=.001)

    @torch.no_grad()
    def predict(loader):
        model.eval()
        return torch.cat([model(batch).cpu() for batch in loader]).numpy()

    best = None
    best_loss = float('inf')
    started = time.perf_counter()
    for epoch in range(1, a.epochs+1):
        model.train()
        for batch in loaders['train']:
            optimizer.zero_grad()
            loss = torch.nn.functional.mse_loss(model(batch), batch.y)
            if not torch.isfinite(loss):
                raise RuntimeError('nonfinite loss')
            loss.backward()
            optimizer.step()
        val_loss = float(np.mean((predict(loaders['val']) - (y[va]-mu)/sd)**2))
        if val_loss < best_loss:
            best_loss, best, best_epoch = val_loss, copy.deepcopy(model.state_dict()), epoch
        print(f'epoch={epoch} val_mse={val_loss:.6f}', flush=True)
    if best is None:
        raise RuntimeError('no finite validation checkpoint')
    model.load_state_dict(best)
    gnn_pred = predict(loaders['test'])*sd+mu
    gnn_seconds = time.perf_counter()-started
    x = np.array([[r[k] for k in BASE] for r in rows])
    rf = RandomForestRegressor(n_estimators=60, min_samples_leaf=2, random_state=42, n_jobs=2)
    start = time.perf_counter()
    rf.fit(x[tr], y[tr])
    rf_pred = rf.predict(x[te])
    rf_seconds = time.perf_counter()-start
    results = []
    for name, pred, seconds in [('echo_gcn', gnn_pred, gnn_seconds), ('rf_multioutput', rf_pred, rf_seconds)]:
        if not np.isfinite(pred).all():
            raise RuntimeError('nonfinite prediction')
        for j, target in enumerate(TARGETS):
            results.append(dict(model=name, target=target, mae=mean_absolute_error(y[te,j], pred[:,j]),
                                r2=r2_score(y[te,j], pred[:,j]), train=len(tr), val=len(va), test=len(te), seconds=seconds))
    with (a.out/'metrics.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
    with (a.out/'predictions.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['id','diameter','spectral_radius','gnn_diameter','gnn_spectral_radius','rf_diameter','rf_spectral_radius'])
        w.writerows([[rows[i]['id'], *y[i], *gp, *rp] for i, gp, rp in zip(te, gnn_pred, rf_pred)])
    torch.save(best, a.out/'model.pt')
    settings.update(status='complete', torch=torch.__version__, pyg=torch_geometric.__version__, best_epoch=best_epoch,
                    best_val_mse=best_loss, target_mean=mu.tolist(), target_std=sd.tolist())
    (a.out/'settings.json').write_text(json.dumps(settings, indent=2), encoding='utf-8')
    print(results, flush=True)


if __name__ == '__main__':
    main()
