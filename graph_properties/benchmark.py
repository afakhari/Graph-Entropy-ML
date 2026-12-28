"""CPU graph property benchmark. Run from repository root."""
import argparse
import random
import math
import csv
import time
from pathlib import Path
import networkx as nx
import numpy as np
from scipy.sparse.linalg import eigsh
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from graph_properties.vendor.er_simulator import erdos_graph
from graph_properties.dataset_io import load_dataset, FIELDS

FAMILIES = ("er", "ba", "ws", "sbm", "tree", "geometric")

def generate(i, seed):
    r = random.Random((seed << 32) + i)
    n = r.randint(30, 100)
    family = FAMILIES[i % len(FAMILIES)]
    if family == "er":
        g = erdos_graph(n, r.uniform(.04,.25), r)
    elif family == "ba":
        g = nx.barabasi_albert_graph(n,r.randint(1,4),seed=r)
    elif family == "ws":
        g = nx.watts_strogatz_graph(n,r.choice([2,4,6,8]),r.random(),seed=r)
    elif family == "sbm":
        g = nx.stochastic_block_model([n//2,n-n//2],[[.18,.025],[.025,.18]],seed=r)
    elif family == "tree":
        g = nx.from_prufer_sequence([r.randrange(n) for _ in range(n-2)])
    else:
        g = nx.random_geometric_graph(n,r.uniform(.12,.35),seed=r)
    result = nx.convert_node_labels_to_integers(g.subgraph(max(nx.connected_components(g),key=len)).copy())
    result.graph['original_n'] = n
    return family, result

def entropy_features(g):
    d = dict(g.degree())
    vol = sum(d.values())
    if not vol:
        return 0., 0.
    h = -sum((x/vol)*math.log2(x/vol) for x in d.values() if x)
    h2 = 0.
    for c in nx.community.greedy_modularity_communities(g):
        vc = sum(d[v] for v in c)
        if not vc:
            continue
        cut = nx.cut_size(g,c)
        h2 += cut/vol*math.log2(vol/vc)
        h2 += sum(d[v]/vol*math.log2(vc/d[v]) for v in c if d[v])
    return h,h2

def row(i,seed):
    family,g = generate(i,seed)
    n,m = len(g),g.number_of_edges()
    d = np.array(list(dict(g.degree()).values()))
    h,h2 = entropy_features(g)
    a = nx.to_scipy_sparse_array(g,dtype=float,format="csr")
    rho = float(eigsh(a,k=1,which="LA",return_eigenvectors=False,v0=np.ones(n))[0]) if n>1 else 0.
    return dict(id=i,family=family,seed=seed,original_n=g.graph['original_n'],graph6=nx.to_graph6_bytes(g,header=False).decode('ascii').strip(),n=n,m=m,degree_std=float(d.std()),degree_max=int(d.max()),clustering=nx.average_clustering(g),h1=h,h2=h2,diameter=nx.diameter(g,usebounds=True),spectral_radius=rho,density=nx.density(g))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--graphs",type=int,default=1000)
    p.add_argument("--seed",type=int,default=42)
    p.add_argument("--out",type=Path,default=Path("property_results"))
    p.add_argument("--generate-only", action="store_true", help="Generate/validate graphs without fitting models")
    args=p.parse_args()
    if args.graphs<60: p.error("at least 60 graphs required")
    args.out.mkdir(parents=True,exist_ok=True)
    rows=[]
    file = args.out / "graphs.csv"
    started = time.perf_counter()
    if file.exists():
        rows = load_dataset(file, args.seed)
        if file.stat().st_size:
            with file.open("rb") as f:
                f.seek(-1, 2)
                if f.read(1) != b"\n":
                    raise ValueError("Existing CSV has no final newline; inspect before appending")
    if len(rows) > args.graphs:
        raise ValueError("Existing dataset exceeds requested count")
    needs_header = not file.exists()
    with file.open("a",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS)
        if needs_header: w.writeheader()
        for i in range(len(rows),args.graphs):
            x=row(i,args.seed)
            w.writerow(x);rows.append(x)
            if (i+1)%100==0: f.flush();print(i+1,flush=True)
    print(f"Dataset rows: {len(rows)}; generation/resume seconds: {time.perf_counter()-started:.3f}",flush=True)
    if args.generate_only:
        return
    base=["n","m","degree_std","degree_max","clustering"]
    results=[]
    for family in FAMILIES:
        train=[x for x in rows if x["family"]!=family]
        test=[x for x in rows if x["family"]==family]
        for target in ("diameter","spectral_radius"):
            for name,features in (("base",base),("entropy",base+["h1","h2"])):
                model=RandomForestRegressor(n_estimators=60,min_samples_leaf=2,n_jobs=2,random_state=args.seed)
                model.fit([[x[k] for k in features] for x in train],[x[target] for x in train])
                pred=model.predict([[x[k] for k in features] for x in test])
                results.append(dict(family=family,target=target,features=name,mae=mean_absolute_error([x[target] for x in test],pred)))
    tmp = args.out / "prediction.csv.tmp"
    with tmp.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
    tmp.replace(args.out / "prediction.csv")
if __name__=="__main__":
    main()
