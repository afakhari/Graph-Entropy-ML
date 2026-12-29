"""Independent two-level structural entropy attribution, not SES reproduction."""
import math
import networkx as nx


def partition_groups(g, communities=None):
    """Validate a partition of a simple undirected graph; ignore edge weights."""
    if g.is_directed() or g.is_multigraph() or nx.number_of_selfloops(g):
        raise ValueError("simple undirected graph required")
    if communities is None:
        communities = (nx.community.greedy_modularity_communities(g, weight=None)
                       if g.number_of_edges() else [{v} for v in g])
    groups = []
    seen = set()
    for group in communities:
        members = list(group)
        c = set(members)
        if not c or len(c) != len(members) or seen & c:
            raise ValueError("communities must be nonempty and disjoint")
        groups.append(c)
        seen.update(c)
    if seen != set(g):
        raise ValueError("communities must partition nodes")
    return groups


def node_scores(g, communities=None):
    groups = partition_groups(g, communities)
    d = dict(g.degree())
    vol = sum(d.values())
    if not vol:
        return dict.fromkeys(g, 0.0)
    scores = {}
    for c in groups:
        vc = sum(d[v] for v in c)
        for v in c:
            cross = sum(u not in c for u in g[v])
            scores[v] = (d[v]/vol*math.log2(vc/d[v])+cross/vol*math.log2(vol/vc)) if d[v] else 0.
    return scores


def representative(g, candidates, budget, communities=None):
    """Round-robin coverage baseline; not a GraphPart reproduction."""
    if budget < 0:
        raise ValueError("negative budget")
    groups = partition_groups(g, communities)
    candidates = set(candidates)
    if not candidates <= set(g):
        raise ValueError("unknown candidate")
    if budget == 0:
        return []
    scores = node_scores(g, groups)
    queues = [sorted(candidates.intersection(c), key=lambda v: (-scores[v], repr(v))) for c in groups]
    queues.sort(key=lambda q: (-scores[q[0]], repr(q[0])) if q else (float("inf"), ""))
    result = []
    for i in range(max(map(len, queues), default=0)):
        for q in queues:
            if i < len(q):
                result.append(q[i])
                if len(result) == budget:
                    return result
    return result


def selection_scores(g, communities, kind):
    """Fixed-partition scores on an unweighted simple graph (bits).

    The SES-style score omits the degree self-term of the fixed-tree
    Shapley attribution (Xie et al., ICLR 2025, Appendix G).
    Reduction is the vertex contribution to H1-H2, not deletion entropy.
    """
    if kind == "structural":
        return node_scores(g, communities)
    groups = partition_groups(g, communities)
    degrees = dict(g.degree())
    volume = sum(degrees.values())
    if not volume:
        return dict.fromkeys(g, 0.0)
    out = {}
    for c in groups:
        vc = sum(degrees[v] for v in c)
        for v in c:
            d = degrees[v]
            b = sum(u not in c for u in g[v])
            if kind == "degree":
                out[v] = float(d)
            elif kind == "boundary":
                out[v] = float(b)
            elif not d:
                out[v] = 0.0
            elif kind == "ses":
                out[v] = ((d-b)*math.log2(vc)+b*math.log2(volume))/volume
            elif kind == "reduction":
                out[v] = (d-b)/volume*math.log2(volume/vc)
            elif kind == "h1":
                out[v] = d/volume*math.log2(volume/d)
            else:
                raise ValueError(f"Unknown score: {kind}")
    return out


def eligible_coverage(pool, groups, labeled):
    """Return all eligible nodes in least-labeled non-exhausted communities."""
    pool, labeled = set(pool), set(labeled)
    groups = [set(c) for c in groups]
    candidates = [(len(c & labeled), c & pool) for c in groups if c & pool]
    if not candidates:
        raise ValueError("Empty acquisition pool")
    minimum = min(count for count, _ in candidates)
    return set().union(*(nodes for count, nodes in candidates if count == minimum))
