"""Independent two-level structural entropy attribution, not SES reproduction."""
import math
import networkx as nx

def node_scores(g, communities=None):
    if g.is_directed() or g.is_multigraph() or nx.number_of_selfloops(g):
        raise ValueError("simple undirected graph required")
    d=dict(g.degree())
    vol=sum(d.values())
    if not vol:
        return dict.fromkeys(g,0.0)
    groups=list(nx.community.greedy_modularity_communities(g) if communities is None else communities)
    if set().union(*map(set,groups))!=set(g) or sum(map(len,groups))!=len(g):
        raise ValueError("communities must partition nodes")
    scores={}
    for group in groups:
        c=set(group)
        vc=sum(d[v] for v in c)
        for v in c:
            cross=sum(u not in c for u in g[v])
            scores[v]=(d[v]/vol*math.log2(vc/d[v])+cross/vol*math.log2(vol/vc)) if d[v] else 0.
    return scores

def representative(g, candidates, budget, communities=None):
    """Round-robin coverage baseline; not a GraphPart reproduction."""
    if budget<0: raise ValueError("negative budget")
    if budget==0: return []
    groups=list((nx.community.greedy_modularity_communities(g) if g.number_of_edges() else [{v} for v in g]) if communities is None else communities)
    scores=node_scores(g,groups)
    candidates=set(candidates)
    if not candidates<=set(g): raise ValueError("unknown candidate")
    queues=[sorted(candidates.intersection(c),key=lambda v:(-scores[v],repr(v))) for c in groups]
    queues.sort(key=lambda q:(-scores[q[0]],repr(q[0])) if q else (float("inf"),""))
    result=[]
    for i in range(max(map(len,queues),default=0)):
        for q in queues:
            if i<len(q):
                result.append(q[i])
                if len(result)==budget:return result
    return result
