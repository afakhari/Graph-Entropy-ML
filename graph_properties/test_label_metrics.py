import unittest
import math
import networkx as nx
from graph_properties.label_metrics import label_metrics

class LabelMetricsTests(unittest.TestCase):
    def test_perfect_homophily(self):
        g=nx.Graph([(0,1),(2,3)])
        m=label_metrics(g,{0:0,1:0,2:1,3:1})
        for key in ("label_entropy","edge_homophily","adjusted_homophily","label_informativeness"):
            self.assertAlmostEqual(m[key],1.)
    def test_perfect_heterophily(self):
        g=nx.complete_bipartite_graph(2,2)
        m=label_metrics(g,{0:0,1:0,2:1,3:1})
        self.assertAlmostEqual(m["label_informativeness"],1.)
        self.assertAlmostEqual(m["adjusted_homophily"],-1.)
    def test_independence(self):
        g=nx.Graph([(0,1),(2,3),(0,2),(1,3)])
        m=label_metrics(g,{0:0,1:0,2:1,3:1})
        self.assertAlmostEqual(m["label_informativeness"],0.)
        self.assertAlmostEqual(m["adjusted_homophily"],0.)
    def test_undefined(self):
        self.assertTrue(math.isnan(label_metrics(nx.empty_graph(2),{0:0,1:1})["label_informativeness"]))
        self.assertTrue(math.isnan(label_metrics(nx.path_graph(2),{0:0,1:0})["label_informativeness"]))
