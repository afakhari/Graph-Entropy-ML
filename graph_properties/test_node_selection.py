import unittest
import networkx as nx
from graph_properties.node_selection import node_scores, representative
from graph_properties.benchmark import entropy_features

class NodeSelectionTests(unittest.TestCase):
    def test_conservation(self):
        for g in [nx.path_graph(10),nx.complete_graph(8),nx.karate_club_graph()]:
            # Remove weights so partition and cut use the same unweighted graph.
            for _, _, attrs in g.edges(data=True):
                attrs.clear()
            self.assertAlmostEqual(sum(node_scores(g).values()),entropy_features(g)[1])
    def test_coverage(self):
        g=nx.path_graph(8)
        groups=[set(range(4)),set(range(4,8))]
        result=representative(g,{1,2,5,6},2,groups)
        self.assertEqual(len(result),2)
        self.assertTrue(set(result)<={1,2,5,6})
        self.assertEqual(sum(v<4 for v in result),1)
        self.assertEqual(representative(g,{1},0,groups),[])
        self.assertEqual(len(representative(g,{1,5},10,groups)),2)
    def test_empty_edges(self):
        g=nx.empty_graph(4)
        self.assertEqual(node_scores(g),dict.fromkeys(g,0.0))
        self.assertEqual(len(representative(g,{1,2},2)),2)
    def test_invalid_partition(self):
        with self.assertRaises(ValueError):
            node_scores(nx.path_graph(4),[{0,1},{1,2,3}])
if __name__=="__main__":
    unittest.main()
