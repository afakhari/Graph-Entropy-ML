"""Entropy acquisition scores for undirected simple graphs (natural logarithms)."""
import torch


def undirected_edges(edge_index, num_nodes):
    """Remove loops and duplicate arcs, then make each edge bidirectional."""
    edge_index = edge_index.long()
    src, dst = edge_index
    keep = src != dst
    src, dst = src[keep], dst[keep]
    keys = torch.unique(torch.cat((src * num_nodes + dst, dst * num_nodes + src)))
    return keys // num_nodes, keys % num_nodes


def local_entropy_scores(entropy, edge_index, weight=0.5):
    """Convex combination of node entropy and mean one-hop neighbor entropy."""
    if not 0 <= weight <= 1:
        raise ValueError("weight must be in [0, 1]")
    src, dst = undirected_edges(edge_index.to(entropy.device), entropy.numel())
    sums = torch.zeros_like(entropy)
    counts = torch.zeros_like(entropy)
    sums.index_add_(0, src, entropy[dst])
    counts.index_add_(0, src, torch.ones_like(entropy[dst]))
    neighbor = torch.where(counts > 0, sums / counts.clamp_min(1), entropy)
    return weight * entropy + (1 - weight) * neighbor


def entropy_variation_scores(edge_index, num_nodes):
    """Signed H(G)-H(G-v), using degree-normalized Shannon entropy.

    Deleting v reduces its neighbors' degrees by one. Compute all changes
    without constructing n separate graphs. Empty graphs have entropy zero.
    """
    src, dst = undirected_edges(edge_index, num_nodes)
    degree = torch.bincount(src, minlength=num_nodes).to(torch.float64)
    def xlogx(x):
        return x * x.clamp_min(1).log()
    volume = degree.sum()
    if volume == 0:
        return torch.zeros_like(degree)
    terms = xlogx(degree)
    total = terms.sum()
    original = volume.log() - total / volume
    corrections = torch.zeros_like(degree)
    corrections.index_add_(0, src, (xlogx((degree[dst] - 1).clamp_min(0)) - terms[dst]))
    remaining_volume = volume - 2 * degree
    remaining_terms = total - terms + corrections
    safe = remaining_volume.clamp_min(1)
    after = torch.where(remaining_volume > 0, safe.log() - remaining_terms / safe, 0.0)
    return original - after
