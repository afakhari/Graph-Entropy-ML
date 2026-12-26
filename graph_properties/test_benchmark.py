import unittest
import random
import math
import networkx as nx
import numpy as np
from graph_properties.vendor.er_simulator import erdos_graph
from graph_properties.benchmark import generate, entropy_features, row, FAMILIES

class PropertyTests(unittest.TestCase):
    def test_er_endpoints(self):
        for p,m in [(0,0),(1,1225)]:
            g=erdos_graph(50,p,random.Random(42))
            self.assertEqual(len(g),50)
            self.assertEqual(g.number_of_edges(),m)
    def test_er_expectation(self):
        for p in [.01,.1,.5]:
            samples=[erdos_graph(50,p,random.Random(i)) for i in range(500)]
            self.assertTrue(all(len(g)==50 and nx.number_of_selfloops(g)==0 for g in samples))
            expected=1225*p
            se=math.sqrt(1225*p*(1-p)/500)
            self.assertLess(abs(np.mean([g.number_of_edges() for g in samples])-expected),5*se)
    def test_entropy(self):
        self.assertEqual(entropy_features(nx.empty_graph(1)),(0.,0.))
        h1,h2=entropy_features(nx.complete_graph(5))
        self.assertAlmostEqual(h1,math.log2(5))
        self.assertAlmostEqual(h2,h1)
    def test_families(self):
        for i in range(12):
            family,g=generate(i,42)
            self.assertEqual(family,FAMILIES[i%6])
            self.assertTrue(nx.is_connected(g))
            self.assertEqual(set(g.edges),set(generate(i,42)[1].edges))
            x=row(i,42)
            self.assertAlmostEqual(x['spectral_radius'],np.linalg.eigvalsh(nx.to_numpy_array(g))[-1],places=7)
            self.assertEqual(x['diameter'],nx.diameter(g))
            self.assertAlmostEqual(x['density'],nx.density(g))
            self.assertGreaterEqual(x['h2'],0)
            self.assertLessEqual(x['h2'],x['h1']+1e-10)
if __name__=='__main__':
    unittest.main()
