"""Fast checks of mathematical identities, coverage logic and reporting."""
import math
import tempfile
import unittest
from pathlib import Path
import networkx as nx
from graph_properties.node_selection import node_scores, selection_scores, eligible_coverage
from revision_report import aulc, check_pairs, report


class RevisionTests(unittest.TestCase):
    def test_entropy_identities(self):
        for g in (nx.path_graph(8), nx.star_graph(5), nx.karate_club_graph(), nx.empty_graph(4)):
            groups = list(nx.community.greedy_modularity_communities(g)) if g.number_of_edges() else [{v} for v in g]
            h2 = node_scores(g,groups)
            h1 = selection_scores(g,groups,"h1")
            reduction = selection_scores(g,groups,"reduction")
            ses = selection_scores(g,groups,"ses")
            W = 2*g.number_of_edges()
            for v in g:
                d = g.degree(v)
                self.assertAlmostEqual(h1[v]-h2[v],reduction[v],places=12)
                self.assertAlmostEqual(ses[v]-h2[v],d/W*math.log2(d) if W and d else 0.,places=12)
                self.assertEqual(selection_scores(g,groups,"degree")[v],d)

    def test_coverage(self):
        groups = [{0,1},{2,3,4},{5,6}]
        self.assertEqual(eligible_coverage({1,3,4,6},groups,{0,2}),{6})
        self.assertEqual(eligible_coverage({1,3,4},groups,{0,2,5}),{1,3,4})
        with self.assertRaises(ValueError):
            eligible_coverage(set(),groups,set())

    def test_actual_coverage_ablation(self):
        from types import SimpleNamespace
        from unittest.mock import patch
        import torch
        from graph_al.acquisition.config import AcquisitionStrategyByDataAttributeConfig, DataAttribute
        from graph_al.acquisition.data_attribute import AcquisitionStrategyByDataAttribute
        g=nx.Graph([(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,3)])
        edges=torch.tensor(list(g.edges())+[(v,u) for u,v in g.edges()]).T
        train=torch.tensor([True,False,False,False,False,False])
        pool=~train
        dataset=SimpleNamespace(num_nodes=6,data=SimpleNamespace(edge_index=edges,mask_train=train,mask_train_pool=pool))
        def strategy(attribute):
            x=AcquisitionStrategyByDataAttribute(AcquisitionStrategyByDataAttributeConfig(attribute=attribute))
            x.pool=lambda *args: pool
            return x
        with patch('networkx.community.greedy_modularity_communities',return_value=[{0,1,2},{3,4,5}]):
            with patch('graph_properties.node_selection.selection_scores',side_effect=AssertionError('entropy computed')):
                x=strategy(DataAttribute.COMMUNITY_COVERAGE)
                idx,_=x.acquire_one(torch.zeros_like(train),None,None,dataset,None,torch.Generator().manual_seed(42))
                self.assertIn(idx,{3,4,5})
            x=strategy(DataAttribute.DEGREE_COVERAGE)
            idx,_=x.acquire_one(torch.zeros_like(train),None,None,dataset,None,torch.Generator().manual_seed(42))
            self.assertEqual(idx,3)

    def test_aulc(self):
        self.assertAlmostEqual(aulc([0.,.5,1.]),.5)
        self.assertAlmostEqual(aulc([.2,.8]),.5)

    def test_paired_report(self):
        def row(method,seed,curve):
            return dict(dataset="toy",method=method,seed=seed,elapsed_seconds=1,
                        audit=dict(fingerprint={"initial":[0],"mask_val":"v","mask_test":"t"},
                        curves={"macro_f1/test":curve},training_seconds=[1]*3,
                        acquisition_seconds=[0,1,1],training_epochs=[2]*3,best_epochs=[1]*3))
        records = [row("structural_coverage",42,[.2,.4,.6]),row("community_coverage",42,[.2,.3,.4]),
                   row("structural_coverage",43,[.2,.5,.7]),row("community_coverage",43,[.2,.3,.5])]
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            report(root,records,[42,43])
            import csv
            with (root/"ablation_summary.csv").open() as f:
                r = next(csv.DictReader(f))
            self.assertEqual(r["complete"],"True")
            self.assertAlmostEqual(float(r["final_delta_mean_pp"]),20.)
        records[-1]["audit"]["fingerprint"]["initial"]=[1]
        with self.assertRaises(ValueError):
            check_pairs(records)

    def test_checkpoint_copy(self):
        import torch
        from graph_al.model.trainer.config import EarlyStoppingConfig
        from graph_al.model.trainer.early_stopping import EarlyStopping
        m = torch.nn.Linear(2,1)
        cfg = EarlyStoppingConfig(save_model_state=True)
        stop = EarlyStopping(cfg)
        stop.step({cfg.monitor:1.0},0,m)
        expected = stop.best_state["weight"].clone()
        with torch.no_grad():
            m.weight.add_(1)
        torch.testing.assert_close(stop.best_state["weight"],expected)


if __name__=="__main__":
    unittest.main()
