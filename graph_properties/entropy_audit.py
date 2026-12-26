"""CPU-only structural entropy reference audit; no model training."""
import argparse
import csv
import math
from pathlib import Path
import zipfile
import networkx as nx
import numpy as np
from scipy.stats import entropy, spearmanr
from graph_properties.node_selection import node_scores
from graph_properties.vendor.selib.metrics import structural_entropy_2d

TOL = 1e-10
FAMILIES = ('er', 'ba', 'ws', 'sbm', 'tree', 'geometric')


def audit(g, groups):
    membership = {v: i for i, group in enumerate(groups) for v in group}
    degrees = np.array([g.degree(v) for v in g], dtype=float)
    h1 = float(entropy(degrees, base=2)) if degrees.sum() else 0.
    ref = structural_entropy_2d(g, [membership[v] for v in g])
    values = node_scores(g, groups)
    scores = np.array([values[v] for v in g])
    error = abs(float(scores.sum()) - ref)
    if error > TOL or ref < -TOL or ref > h1 + TOL or np.any(scores < -TOL):
        raise AssertionError((g.number_of_nodes(), error, h1, ref))
    rho = float(spearmanr(degrees, scores).statistic) if np.ptp(degrees) and np.ptp(scores) else float('nan')
    return h1, ref, error, rho


def groups_for(g):
    return list(nx.community.greedy_modularity_communities(g, weight=None)) if g.number_of_edges() else [{v} for v in g]


def atlas_audit():
    count = 0
    max_error = 0.
    for g in nx.graph_atlas_g():
        if not len(g) or not nx.is_connected(g):
            continue
        for groups in ([set(g)], [{v} for v in g], groups_for(g)):
            h1, h2, error, _ = audit(g, groups)
            if len(groups) in (1, len(g)) and abs(h1 - h2) > TOL:
                raise AssertionError('trivial partition must equal H1')
            max_error = max(max_error, error)
            count += 1
    return count, max_error


def load_rows(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            name, = [name for name in z.namelist() if name.endswith('/graphs.csv') or name == 'graphs.csv']
            import io
            with z.open(name) as f:
                return list(csv.DictReader(io.TextIOWrapper(f, encoding='utf-8')))
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--per-family', type=int, default=100)
    args = parser.parse_args()
    if args.per_family < 1:
        parser.error('positive sample size required')
    count, max_error = atlas_audit()
    print(f'Atlas: {count} partition checks, max absolute error {max_error:.3g}', flush=True)
    rows = sorted(load_rows(args.input), key=lambda r: int(r['id']))
    rng = np.random.default_rng(42)
    selected = []
    for family in FAMILIES:
        eligible = [r for r in rows if r['family'] == family]
        if len(eligible) < args.per_family:
            raise ValueError(f'not enough {family} rows')
        selected.extend(eligible[i] for i in rng.choice(len(eligible), args.per_family, replace=False))
    output = []
    for row in sorted(selected, key=lambda r: int(r['id'])):
        g = nx.from_graph6_bytes(row['graph6'].encode('ascii'))
        h1, h2, error, rho = audit(g, groups_for(g))
        output.append(dict(id=row['id'], family=row['family'], n=len(g), h1_error=abs(h1-float(row['h1'])), h2_error=abs(h2-float(row['h2'])), reference_error=error, degree_score_spearman=rho))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(output[0]))
        writer.writeheader()
        writer.writerows(output)
    for key in ('h1_error', 'h2_error', 'reference_error'):
        print(key, 'max', max(r[key] for r in output), 'mismatches', sum(r[key] > TOL for r in output))
    for family in (*FAMILIES, 'all'):
        values = [r['degree_score_spearman'] for r in output if family in ('all', r['family']) and math.isfinite(r['degree_score_spearman'])]
        print(family, len(values), 'median', np.median(values) if values else float('nan'))


if __name__ == '__main__':
    main()
