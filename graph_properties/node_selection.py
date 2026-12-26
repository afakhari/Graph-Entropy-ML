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
