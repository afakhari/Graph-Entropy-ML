"""Validate the existing graph corpus without regenerating or rewriting rows."""
import argparse
import csv
import io
import math
from pathlib import Path
import zipfile
import networkx as nx

FAMILIES = ('er', 'ba', 'ws', 'sbm', 'tree', 'geometric')
FIELDS = ('id', 'family', 'seed', 'original_n', 'graph6', 'n', 'm',
          'degree_std', 'degree_max', 'clustering', 'h1', 'h2', 'diameter',
          'spectral_radius', 'density')
INTEGER = {'id', 'seed', 'original_n', 'n', 'm', 'degree_max', 'diameter'}


def read_stream(stream, seed=None):
    reader = csv.DictReader(stream, strict=True)
    if tuple(reader.fieldnames or ()) != FIELDS:
        raise ValueError('Invalid graph CSV header; preserve original and inspect schema')
    rows = []
    for i, raw in enumerate(reader):
        try:
            if None in raw or any(v is None or v == '' for v in raw.values()):
                raise ValueError('missing or extra fields')
            x = {k: (v if k in ('family', 'graph6') else int(v) if k in INTEGER else float(v))
                 for k, v in raw.items()}
            if not all(math.isfinite(v) for v in x.values() if not isinstance(v, str)):
                raise ValueError('nonfinite value')
            if seed is None:
                seed = x['seed']
            if x['id'] != i or x['seed'] != seed or x['family'] != FAMILIES[i % 6]:
                raise ValueError('incompatible id, seed or family')
            n, m = x['n'], x['m']
            g = nx.from_graph6_bytes(x['graph6'].encode('ascii'))
            if not (1 <= n <= x['original_n'] <= 100 and x['original_n'] >= 30):
                raise ValueError('invalid size')
            if len(g) != n or g.number_of_edges() != m or not nx.is_connected(g):
                raise ValueError('graph6 topology mismatch or disconnected graph')
            if x['degree_max'] != max(dict(g.degree()).values()):
                raise ValueError('degree_max mismatch')
            if not math.isclose(x['density'], nx.density(g), abs_tol=1e-10):
                raise ValueError('density mismatch')
            if not (0 <= x['clustering'] <= 1 + 1e-10 and x['degree_std'] >= 0 and
                    -1e-10 <= x['h2'] <= x['h1'] + 1e-10 and x['h1'] <= math.log2(n) + 1e-10 and
                    (0 if n == 1 else 1) <= x['diameter'] <= n-1 and
                    -1e-10 <= x['spectral_radius'] <= x['degree_max'] + 1e-8):
                raise ValueError('feature or target outside valid bounds')
            rows.append(x)
        except (ValueError, TypeError, UnicodeError, nx.NetworkXException) as exc:
            raise ValueError(f'Invalid graph CSV row {i + 2}: {exc}') from exc
    return rows


def load_dataset(path, seed=None):
    path = Path(path)
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            names = [name for name in z.namelist() if name == 'graphs.csv' or name.endswith('/graphs.csv')]
            if len(names) != 1:
                raise ValueError('expected exactly one graphs.csv in archive')
            with z.open(names[0]) as f:
                return read_stream(io.TextIOWrapper(f, encoding='utf-8'), seed)
    with path.open(newline='', encoding='utf-8') as f:
        return read_stream(f, seed)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('--seed', type=int)
    a = p.parse_args()
    rows = load_dataset(a.input, a.seed)
    print(f'Validated {len(rows)} rows; no data modified')
