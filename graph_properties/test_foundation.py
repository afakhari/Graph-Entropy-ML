import csv
import io
import unittest
import networkx as nx
from graph_properties.dataset_io import FIELDS, read_stream
from graph_properties.node_selection import node_scores, representative
from graph_properties.gnn_demo import split_rows


def fixture():
    g = nx.path_graph(3)
    return dict(id=0, family='er', seed=42, original_n=30,
                graph6=nx.to_graph6_bytes(g, header=False).decode().strip(),
                n=3, m=2, degree_std=0.4714, degree_max=2, clustering=0.,
                h1=1.5, h2=1.5, diameter=2, spectral_radius=2**.5, density=2/3)


def stream(row, fields=FIELDS):
    f = io.StringIO()
    w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
    w.writeheader()
    w.writerow(row)
    f.seek(0)
    return f


class FoundationTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(read_stream(stream(fixture()), 42), [fixture()])

    def test_invalid_row(self):
        for patch in [{'id': 1}, {'family': 'ba'}, {'seed': 41}, {'n': 4}, {'m': 3},
                      {'h1': float('nan')}, {'h2': 2.}, {'density': .1}, {'diameter': 3},
                      {'graph6': 'garbage'}, {'degree_max': 1}, {'clustering': ''}]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                read_stream(stream(dict(fixture(), **patch)), 42)

    def test_invalid_schema(self):
        with self.assertRaises(ValueError):
            read_stream(stream(fixture(), FIELDS[:-1]), 42)

    def test_bad_partition_edgeless(self):
        for groups in [[{0}], [{0, 1}, {1, 2}], [[0, 0], [1, 2]], [{0, 1, 2}, set()]]:
            with self.subTest(groups=groups), self.assertRaises(ValueError):
                node_scores(nx.empty_graph(3), groups)

    def test_empty_and_isolated(self):
        self.assertEqual(node_scores(nx.Graph()), {})
        self.assertEqual(node_scores(nx.empty_graph(3)), dict.fromkeys(range(3), 0.))
        g = nx.path_graph(3)
        g.add_node(3)
        self.assertEqual(node_scores(g, [{0, 1, 2}, {3}])[3], 0.)

    def test_unweighted(self):
        g = nx.karate_club_graph()
        original = node_scores(g)
        for _, _, attrs in g.edges(data=True):
            attrs['weight'] = 999
        self.assertEqual(original, node_scores(g))

    def test_coverage(self):
        self.assertEqual(len(representative(nx.path_graph(8), {1, 2, 5, 6}, 2, [{0,1,2,3}, {4,5,6,7}])), 2)
        with self.assertRaises(ValueError):
            representative(nx.path_graph(3), {10}, 0)

    def test_split_group_disjoint(self):
        rows = [dict(id=i, graph6=nx.to_graph6_bytes(nx.path_graph(3+i%20), header=False).decode().strip()) for i in range(60)]
        _, _, splits = split_rows(rows, 60)
        self.assertEqual(sum(map(len, splits.values())), 60)
        self.assertEqual(len(set().union(*(set(v) for v in splits.values()))), 60)


if __name__ == '__main__':
    unittest.main()
