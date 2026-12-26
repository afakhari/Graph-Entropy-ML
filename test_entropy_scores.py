"""Unit tests for the two graph-aware scoring rules; no datasets needed."""
import unittest
import torch
from graph_al.acquisition.entropy_scores import local_entropy_scores, entropy_variation_scores


class EntropyTests(unittest.TestCase):
    def test_local(self):
        edges = torch.tensor([[0, 1, 1, 2, 1], [1, 0, 2, 1, 1]])
        h = torch.tensor([0.2, 0.8, 0.4, 0.7])
        torch.testing.assert_close(local_entropy_scores(h, edges), torch.tensor([0.5, 0.55, 0.6, 0.7]))
        torch.testing.assert_close(local_entropy_scores(h, edges, 1), h)

    def test_variation_against_deletion(self):
        generator = torch.Generator().manual_seed(7)
        for n in range(1, 12):
            adjacency = torch.rand((n, n), generator=generator) < 0.3
            adjacency = adjacency | adjacency.T
            adjacency.fill_diagonal_(False)
            edges = adjacency.nonzero().T
            def entropy(a):
                d = a.sum(1).double()
                if d.sum() == 0:
                    return torch.tensor(0., dtype=torch.float64)
                p = d[d > 0] / d.sum()
                return -(p * p.log()).sum()
            expected = []
            for v in range(n):
                keep = torch.arange(n) != v
                expected.append(entropy(adjacency) - entropy(adjacency[keep][:, keep]))
            torch.testing.assert_close(entropy_variation_scores(edges, n), torch.stack(expected))

    def test_empty_edges(self):
        edges = torch.empty((2, 0), dtype=torch.long)
        torch.testing.assert_close(entropy_variation_scores(edges, 3), torch.zeros(3, dtype=torch.float64))
        torch.testing.assert_close(local_entropy_scores(torch.ones(3), edges), torch.ones(3))


if __name__ == "__main__":
    unittest.main()
