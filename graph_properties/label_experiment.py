"""Controlled label permutation experiment: topology and class counts fixed."""
import argparse
import csv
import random
from pathlib import Path
import networkx as nx
from graph_properties.label_metrics import label_metrics
from graph_properties.node_selection import node_scores, representative
from graph_properties.benchmark import entropy_features

def experiment(seed):
    rng=random.Random(seed)
    g=nx.stochastic_block_model([50,50],[[.18,.025],[.025,.18]],seed=seed)
    truth={v:g.nodes[v]["block"] for v in g}
    h1,h2=entropy_features(g)
    scores=node_scores(g)
    ranked=sorted(g,key=lambda v:(-scores[v],v))
    covered=representative(g,g,10)
    random_nodes=rng.sample(list(g),10)
    for fraction in (0.,.25,.5,.75,1.):
        labels=truth.copy()
        # Swap equal numbers of labels between blocks, preserving class counts.
        k=round(25*fraction)
        for a,b in zip(rng.sample(list(range(50)),k),rng.sample(list(range(50,100)),k)):
            labels[a],labels[b]=labels[b],labels[a]
        metrics=label_metrics(g,labels)
        for method,nodes in (("random",random_nodes),("structural",ranked[:10]),("coverage",covered)):
            from graph_properties.label_metrics import entropy
            from collections import Counter
            yield dict(seed=seed,swap_fraction=fraction,method=method,h1=h1,h2=h2,**metrics,
                       selected_entropy=entropy(Counter(labels[v] for v in nodes).values()),
                       selected_classes=len(set(labels[v] for v in nodes)))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--seeds",type=int,default=30)
    p.add_argument("--out",type=Path,default=Path("label_results.csv"))
    a=p.parse_args()
    if a.seeds<1:p.error("positive seeds required")
    a.out.parent.mkdir(parents=True,exist_ok=True)
    rows=[r for seed in range(a.seeds) for r in experiment(seed)]
    with a.out.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=="__main__":main()
