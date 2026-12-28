"""E36 descriptive diagnostics from archived data (no model fitting).
Run with Python, numpy, scipy and networkx from paper/. The archived ZIPs
are read from ../research_evidence/raw by default. Generated TeX is committed.
"""
import argparse
import csv
import io
import json
import hashlib
import statistics as stats
import zipfile
from pathlib import Path
import numpy as np
import networkx as nx
from scipy.stats import spearmanr
from prepare_assets import table

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'generated'
DATA = ROOT / 'data'

def rows(blob):
    return list(csv.DictReader(io.StringIO(blob.decode('utf-8-sig'))))

def member(z, suffix):
    names = [name for name in z.namelist() if name.endswith(suffix)]
    if len(names) != 1:
        raise ValueError(f'Expected unique member {suffix}: {names}')
    return z.read(names[0])

def put(name, content):
    (OUT / name).write_text(content, encoding='utf-8', newline='\n')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--raw', type=Path, default=ROOT.parent/'research_evidence'/'raw')
    a = p.parse_args()
    OUT.mkdir(exist_ok=True)
    corpus = a.raw/'property_results_10000.zip'
    evidence = a.raw/'gnn_final_evidence.zip'
    with zipfile.ZipFile(corpus) as z:
        g = rows(member(z, '/graphs.csv'))
    assert len(g)==10000 and len({r['id'] for r in g})==10000
    n,m,h1,h2 = (np.array([float(r[k]) for r in g]) for k in ('n','m','h1','h2'))
    e1,e2,e3 = h1/np.log2(n),h2/np.log2(n),(h1-h2)/h1
    names = ['$H_1$','$H_2$','$e_1$','$e_2$','$e_3$']
    corr = [[float(spearmanr(v,u).statistic) for u in (n,m)] for v in (h1,h2,e1,e2,e3)]
    put('normalization_table.tex',table(['Feature','With $n$','With $m$'],[[k,*[f'{v:.3f}' for v in x]] for k,x in zip(names,corr)],'lrr'))
    with zipfile.ZipFile(evidence) as z:
        pp=[]
        for name in ['results_gnn_demo_600.zip','results_gnn_entropy_600.zip']:
            with zipfile.ZipFile(io.BytesIO(member(z,name))) as r:
                pp.append(rows(member(r,'/predictions.csv')))
    plain,ent=pp
    assert len(plain)==len(ent)==120 and [r['id'] for r in plain]==[r['id'] for r in ent]
    result=[]; deltas={}; quantiles={}
    for t,label in [('diameter','Diameter'),('spectral_radius','Spectral radius')]:
        assert all(p[t]==q[t] for p,q in zip(plain,ent))
        d=np.array([abs(float(p[t])-float(p['gnn_'+t]))-abs(float(q[t])-float(q['gnn_'+t])) for p,q in zip(plain,ent)])
        deltas[t]=d.tolist()
        qs=np.quantile(d,[0,.1,.25,.5,.75,.9,1]);quantiles[t]=qs.tolist()
        result.append([label,str(sum(d>0)),str(sum(d==0)),str(sum(d<0)),f'{d.mean():.3f}',f'{np.median(d):.3f}'])
    put('paired_error_table.tex',table(['Target','Improved','Tied','Worse','Mean $\\Delta$','Median $\\Delta$'],result,'lrrrrr'))
    # Empirical CDF (all 120 points, not a smoothed estimate).
    plot=[r'\begin{tikzpicture}',r'\begin{axis}[paperaxis,width=.88\linewidth,height=5.1cm,xlabel={Paired absolute-error reduction $\Delta$},ylabel={Empirical CDF},xmin=-2.2,xmax=2.3,ymin=0,ymax=1.04,legend pos=north west,legend style={draw=none},enlarge y limits=false]']
    plot.append(r'\addplot[Slate,dashed,forget plot] coordinates {(0,0)(0,1)};')
    for t,label,color,style in [('diameter','Diameter','Navy','solid'),('spectral_radius','Spectral radius','Teal','densely dashed')]:
        d=sorted(deltas[t]);coords=' '.join(f'({x:.6f},{(i+1)/len(d):.6f})' for i,x in enumerate(d))
        plot += [r'\addplot[const plot,thick,color='+color+','+style+r'] coordinates {('+f'{d[0]:.6f},0) '+coords+'};',r'\addlegendentry{'+label+'}']
    plot += [r'\end{axis}',r'\end{tikzpicture}']
    put('paired_error_cdf.tex','\n'.join(plot)+'\n')
    contrasts=[]; full=[]
    for ds,file,scale,col in [('Cora-ML','matched_per_seed.csv',100,'normalized_auc_mean'),('CiteSeer','citeseer_per_seed.csv',1,'aulc')]:
        vals={(r['strategy'],int(r['seed'])):scale*float(r[col]) for r in rows((DATA/file).read_bytes()) if r['metric']=='macro_f1/test'}
        for base,label in [('random','Random'),('structural_entropy','Structural entropy'),('community_coverage','Community coverage')]:
            v=[vals['structural_coverage',s]-vals[base,s] for s in (42,43,44)]
            contrasts.append([ds,label,*[f'{x:+.2f}' for x in v],f'{stats.mean(v):+.2f}',f'{stats.stdev(v):.2f}'])
            full.append(dict(dataset=ds,baseline=base,seed_differences=v,mean=stats.mean(v),sample_sd=stats.stdev(v)))
    put('paired_auc_table.tex',table(['Dataset','Baseline','42','43','44','Mean','SD'],contrasts,'llrrrrr'))
    # Real graphs selected by an explicit deterministic rule: first retained n=30 per family.
    panels=[]; examples=[]
    palette=['Teal','Navy','Rust','Slate','Teal!55!Navy','Rust!45!Navy','Slate!50!Teal','Navy!60!black']
    for fam,label in [('er','ER'),('ba','BA'),('ws','WS'),('sbm','SBM'),('tree','Tree'),('geometric','Geometric')]:
        r=next(r for r in g if r['family']==fam and int(r['n'])==30)
        graph=nx.from_graph6_bytes(r['graph6'].encode('ascii'))
        pos=nx.spring_layout(graph,seed=42,iterations=100)
        comm=list(nx.community.greedy_modularity_communities(graph,weight=None))
        membership={v:i for i,c in enumerate(comm) for v in c}
        pxy=np.array([pos[v] for v in graph]);pxy=pxy/(np.max(np.abs(pxy)) or 1)
        coords={v:tuple(pxy[i]) for i,v in enumerate(graph)}
        tex=[r'\begin{tikzpicture}[x=1.72cm,y=1.35cm]',r'\path[use as bounding box] (-1.10,-1.13) rectangle (1.10,1.13);']
        tex += [f'\\coordinate (v{v}) at ({x:.4f},{y:.4f});' for v,(x,y) in coords.items()]
        for u,v in graph.edges:
            style='Slate!55,thin' if membership[u]==membership[v] else 'Rust!70,densely dashed,thin'
            tex.append(f'\\draw[{style}] (v{u})--(v{v});')
        for v in graph:
            tex.append(f'\\fill[{palette[membership[v]%len(palette)]}] (v{v}) circle[radius=1.35pt];')
        tex += [r'\end{tikzpicture}']
        panels.append(r'\begin{minipage}[t]{.32\linewidth}\centering\small\textbf{'+label+r'}\par'+'\n'+'\n'.join(tex)+r'\par\footnotesize $m='+r['m']+r',\ D='+r['diameter']+r'$\end{minipage}')
        examples.append(dict(family=fam,id=int(r['id']),n=int(r['n']),m=int(r['m']),diameter=int(r['diameter'])))
    put('family_examples.tex','\n\\hfill\n'.join(panels[:3])+'\n\\par\\medskip\n'+'\n\\hfill\n'.join(panels[3:])+'\n')
    put('review_manifest.json',json.dumps({'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (corpus,evidence)},'spearman_n_m':dict(zip(['h1','h2','e1','e2','e3'],corr)),'spearman_e2_e3':float(spearmanr(e2,e3).statistic),'paired_error':{k:{'mean':stats.mean(d),'median':stats.median(d),'improved':sum(x>0 for x in d),'worse':sum(x<0 for x in d),'quantiles_0_10_25_50_75_90_100':quantiles[k]} for k,d in deltas.items()},'paired_auc':full,'family_examples':examples,'networkx':nx.__version__},indent=2)+'\n')
    print('E36 diagnostics generated from 10,000 corpus rows, 120 paired predictions and 39 active-learning runs.')

if __name__=='__main__':
    main()
