"""Descriptive topology diagnostics; never consult unknown class labels."""
import csv
import networkx as nx
from graph_properties.node_selection import selection_scores


def write_node_diagnostics(dataset, outdir):
    g=nx.Graph()
    g.add_nodes_from(range(dataset.num_nodes))
    g.add_edges_from(dataset.data.edge_index.detach().cpu().t().tolist())
    g.remove_edges_from(list(nx.selfloop_edges(g)))
    groups=list(nx.community.greedy_modularity_communities(g,weight=None)) if g.number_of_edges() else [{v} for v in g]
    membership={v:i for i,c in enumerate(groups) for v in c}
    scores={kind:selection_scores(g,groups,kind) for kind in ("degree","boundary","structural","ses","reduction","h1")}
    with (outdir/"node_diagnostics.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow(["node","community","community_size",*scores])
        for v in range(dataset.num_nodes):
            w.writerow([v,membership[v],len(groups[membership[v]]),*[a[v] for a in scores.values()]])
