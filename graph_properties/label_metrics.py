"""Evaluation-only label metrics; Platonov et al., NeurIPS 2023.
https://arxiv.org/abs/2209.06177
Independent implementation, not copied source.
"""
import math
from collections import Counter

def entropy(counts):
    total=sum(counts)
    return -sum(c/total*math.log2(c/total) for c in counts if c) if total else 0.

def label_metrics(g, labels):
    if g.is_directed() or g.is_multigraph():
        raise ValueError("simple undirected graph required")
    pairs=Counter()
    for u,v in g.edges():
        if u==v: raise ValueError("self loops not supported")
        a,b=labels[u],labels[v]
        pairs[a,b]+=1
        pairs[b,a]+=1
    marginal=Counter()
    for (a,b),c in pairs.items(): marginal[a]+=c
    total=sum(marginal.values())
    h=entropy(marginal.values())
    joint=entropy(pairs.values())
    baseline=sum((c/total)**2 for c in marginal.values()) if total else float("nan")
    edge_h=sum(c for (a,b),c in pairs.items() if a==b)/total if total else float("nan")
    return dict(label_entropy=entropy(Counter(labels[v] for v in g).values()),
                edge_homophily=edge_h,
                adjusted_homophily=(edge_h-baseline)/(1-baseline) if total and baseline<1 else float("nan"),
                label_informativeness=max(0.,min(1.,(2*h-joint)/h)) if h>0 else float("nan"))
