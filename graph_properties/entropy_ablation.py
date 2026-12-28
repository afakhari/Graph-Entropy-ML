"""Frozen exploratory entropy ablation on existing data, not a new held-out test."""
import argparse
import csv
from pathlib import Path
import networkx as nx
import numpy as np
from scipy.stats import spearmanr
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GroupShuffleSplit
from graph_properties.entropy_audit import load_rows

BASE = ('n', 'm', 'degree_std', 'degree_max', 'clustering')
TARGETS = ('diameter', 'spectral_radius')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--input', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--split', choices=('grouped', 'size'))
    p.add_argument('--target', choices=TARGETS)
    p.add_argument('--arms', nargs='+', choices=('base', 'h1', 'h2', 'raw', 'normalized'))
    args = p.parse_args()
    if args.out.exists():
        p.error('output exists; choose a fresh path')
    rows = sorted(load_rows(args.input), key=lambda r: int(r['id']))
    data = {k: np.array([float(r[k]) for r in rows]) for k in (*BASE, *TARGETS, 'h1', 'h2')}
    if not all(np.isfinite(v).all() for v in data.values()):
        raise ValueError('nonfinite values')
    logn = np.log2(data['n'])
    data['h1_norm'] = np.divide(data['h1'], logn, out=np.zeros_like(logn), where=logn > 0)
    data['h2_norm'] = np.divide(data['h2'], logn, out=np.zeros_like(logn), where=logn > 0)
    data['compression'] = np.divide(data['h1'] - data['h2'], data['h1'], out=np.zeros_like(logn), where=data['h1'] > 0)
    arms = {'base': BASE, 'h1': BASE + ('h1',), 'h2': BASE + ('h2',), 'raw': BASE + ('h1', 'h2'), 'normalized': BASE + ('h1_norm', 'h2_norm', 'compression')}
    for feature in ('h1', 'h2', 'h1_norm', 'h2_norm', 'compression'):
        print(feature, 'Spearman(n,m):', *(round(float(spearmanr(data[feature], data[k]).statistic), 6) for k in ('n', 'm')), flush=True)
    splits = {}
    if args.split in (None, 'grouped'):
        groups = [nx.weisfeiler_lehman_graph_hash(nx.from_graph6_bytes(r['graph6'].encode('ascii'))) for r in rows]
        splits['grouped'] = next(GroupShuffleSplit(n_splits=1, test_size=.2, random_state=42).split(rows, groups=groups))
    if args.split in (None, 'size'):
        splits['size'] = (np.flatnonzero(data['n'] <= 80), np.flatnonzero(data['n'] > 80))
    results = []
    for split, (train, test) in splits.items():
        for target in TARGETS:
            if args.target and target != args.target:
                continue
            y = data[target]
            for name, features in arms.items():
                if args.arms and name not in args.arms:
                    continue
                x = np.column_stack([data[k] for k in features])
                model = RandomForestRegressor(n_estimators=60, min_samples_leaf=2, n_jobs=2, random_state=42)
                model.fit(x[train], y[train])
                pred = model.predict(x[test])
                result = dict(split=split, target=target, features=name, train=len(train), test=len(test), mae=mean_absolute_error(y[test], pred), r2=r2_score(y[test], pred))
                results.append(result)
                print(result, flush=True)
                args.out.parent.mkdir(parents=True, exist_ok=True)
                tmp = args.out.with_suffix(args.out.suffix + '.tmp')
                with tmp.open('w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=list(results[0]))
                    writer.writeheader()
                    writer.writerows(results)
                tmp.replace(args.out)


if __name__ == '__main__':
    main()
