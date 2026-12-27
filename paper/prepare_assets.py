"""Deterministic LaTeX assets from audited CSVs; no model training or plotting dependencies."""
import csv
import hashlib
import json
import statistics as stats
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
OUT = ROOT / 'generated'
LABEL = {'random':'Random','age':'AGE','predictive_entropy':'Predictive entropy',
         'graph_entropy_variation':'Entropy variation','degree':'Degree','feat_prop':'FeatProp (seq.)',
         'structural_entropy':'Structural entropy','community_coverage':'Community coverage',
         'structural_coverage':'Structural coverage'}
FAMILY = {'er':'ER','ba':'BA','ws':'WS','sbm':'SBM','tree':'Tree','geometric':'Geometric','all':'All'}
TARGET = {'diameter':'Diameter','spectral_radius':'Spectral radius'}
COLORS = {'random':'Navy','structural_entropy':'Rust','community_coverage':'Slate','structural_coverage':'Teal'}

def read(name):
    with (DATA/name).open(newline='',encoding='utf-8') as f:
        return list(csv.DictReader(f))

def write(name,text):
    (OUT/name).write_text(text,encoding='utf-8',newline='\n')

def table(header, rows, align):
    return '\\begin{tabular}{'+align+'}\n\\toprule\n'+' & '.join(header)+r' \\'+'\n\\midrule\n'+'\n'.join(' & '.join(r)+r' \\' for r in rows)+'\n\\bottomrule\n\\end{tabular}\n'

def coords(values):
    return ' '.join(f'({x},{y:.8f})' for x,y in values)

def main():
    OUT.mkdir(exist_ok=True)
    rf=read('entropy_feature_ablation.csv')
    gnn=read('gnn_entropy_comparison.csv')
    assert len(rf)==20 and len(gnn)==14
    rfidx={(r['split'],r['target'],r['features']):r for r in rf}
    assert len(rfidx)==20
    rrows=[]; gains=[]
    for split in ('grouped','size'):
        for target in TARGET:
            vals=[float(rfidx[split,target,a]['mae']) for a in ('base','h1','h2','raw','normalized')]
            gain=100*(1-vals[-1]/vals[0]); gains.append(gain)
            rrows.append([split.title(),TARGET[target],*[f'{x:.4f}' for x in vals],f'{gain:.2f}'])
    write('rf_table.tex',table(['Split','Target','Base','$H_1$','$H_2$','Raw','Norm.','Gain (\\%)'],rrows,'llrrrrrr'))
    gidx={(r['family'],r['target']):r for r in gnn}
    assert len(gidx)==14
    grows=[]
    for name,prefix in [('GCN','plain'),('GCN + entropy','entropy'),('Random forest','rf')]:
        grows.append([name,*[f'{float(gidx["all",t][prefix+"_"+m]):.4f}' for t in TARGET for m in ('mae','r2')]])
    write('gnn_table.tex',table(['Model','Diameter MAE','$R^2$','Spectral MAE','$R^2$'],grows,'lrrrr'))
    write('family_table.tex',table(['Family','Target','$n$','GCN','GCN + Ent.','RF','Gain (\\%)'],[[FAMILY[r['family']],TARGET[r['target']],r['count'],*[f'{float(r[k]):.4f}' for k in ('plain_mae','entropy_mae','rf_mae')],f'{float(r["relative_mae_reduction_pct"]):.2f}'] for r in gnn],'llrrrrr'))
    runs={}
    for dataset,name,scale,final,auc in [('Cora-ML','matched_per_seed.csv',100,'final_mean','normalized_auc_mean'),('CiteSeer','citeseer_per_seed.csv',1,'final','aulc')]:
        for r in read(name):
            k=(dataset,r['strategy'],r['metric'])
            runs.setdefault(k,[]).append((int(r['seed']),scale*float(r[final]),scale*float(r[auc])))
    assert len(runs)==26 and all({v[0] for v in x}=={42,43,44} and len(x)==3 for x in runs.values())
    def cell(vals):
        return '$'+f'{stats.mean(vals):.2f} \\pm {stats.stdev(vals):.2f}$'
    for dataset,slug in [('Cora-ML','cora'),('CiteSeer','citeseer')]:
        rows=[]
        for method in LABEL:
            if (dataset,method,'macro_f1/test') not in runs: continue
            v=[runs[dataset,method,m] for m in ('accuracy/test','macro_f1/test')]
            rows.append([LABEL[method],*[cell([x[j] for x in a]) for a in v for j in (1,2)]])
        write(slug+'_table.tex',table(['Strategy','Acc. final','Acc. AULC','F1 final','F1 AULC'],rows,'lrrrr'))
    curves=read('learning_curves.csv')
    assert len(curves)==273
    cidx={(r['dataset'],r['strategy'],int(r['step'])):r for r in curves}
    assert len(cidx)==273
    for dataset,slug in [('Cora-ML','cora'),('CiteSeer','citeseer')]:
        plot=[r'\begin{tikzpicture}',r'\begin{axis}[paperaxis,width=\linewidth,height=5.1cm,xlabel={Acquired nodes},ylabel={Macro-F1 (\%)},xmin=0,xmax=20,ymin=20,ymax=90,enlarge y limits=false,legend columns=2,legend style={at={(0.5,-0.28)},anchor=north,font=\footnotesize,draw=none}]']
        for method,color in COLORS.items():
            xy=[(s,100*float(cidx[dataset,method,s]['mean'])) for s in range(21)]
            plot.append(r'\addplot[color='+color+',thick,mark=none'+(',dashed' if method=='structural_entropy' else '')+'] coordinates {'+coords(xy)+'};')
            plot.append(r'\addlegendentry{'+LABEL[method]+'}')
            if method in ('random','structural_coverage'):
                errors=' '.join(f"({step},{100*float(cidx[dataset,method,step]['mean']):.5f}) +- (0,{100*float(cidx[dataset,method,step]['std']):.5f})" for step in (0,5,10,15,20))
                plot.append(r'\addplot[color='+color+r',only marks,mark=none,forget plot,error bars/.cd,y dir=both,y explicit] coordinates {'+errors+'};')
        plot.extend([r'\end{axis}',r'\end{tikzpicture}'])
        write(slug+'_curve.tex','\n'.join(plot)+'\n')
    write('rf_gain.tex',r'''\begin{tikzpicture}
\begin{axis}[paperaxis,xbar,width=.87\linewidth,height=4.8cm,enlarge y limits=.20,xlabel={MAE reduction (\%)},symbolic y coords={Size spectral,Size diameter,Grouped spectral,Grouped diameter},ytick=data,xmin=0,xmax=11,nodes near coords,nodes near coords style={font=\footnotesize},point meta=x,bar width=12pt]
\addplot[fill=Teal,draw=none] coordinates {'''+ ' '.join(f'({v:.2f},{k})' for v,k in zip(gains,['Grouped diameter','Grouped spectral','Size diameter','Size spectral']))+r'''};
\end{axis}
\end{tikzpicture}
''')
    for t,slug in [('diameter','diameter'),('spectral_radius','spectral')]:
        row=gidx['all',t]
        write('gnn_'+slug+'.tex',r'''\begin{tikzpicture}
\begin{axis}[paperaxis,ybar,width=\linewidth,height=4.9cm,ylabel={MAE},symbolic x coords={GCN,GCN+SE,RF},xtick={GCN,GCN+SE,RF},ymin=0,enlarge x limits=0.25,bar width=16pt,bar shift=0pt,nodes near coords,nodes near coords style={font=\footnotesize},point meta=y]
'''+ '\n'.join(r'\addplot[fill='+c+r',draw=none] coordinates {('+name+','+f'{float(row[key]):.4f}'+')};' for c,name,key in [('Navy','GCN','plain_mae'),('Teal','GCN+SE','entropy_mae'),('Slate','RF','rf_mae')])+r'''
\end{axis}
\end{tikzpicture}
''')
    audit=read('classical_comparison.csv')
    write('classical_table.tex',table(['Target','Method','MAE','Eval. (s)','Fit (s)'],[[TARGET[r['target']],r['method'].replace('_',' '),f'{float(r["mae"]):.4g}',f'{float(r["seconds"]):.4f}',f'{float(r["training_seconds"]):.4f}'] for r in audit],'llrrr'))
    write('asset_manifest.json',json.dumps({'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(DATA.glob('*.csv'))},'rows':{'rf':len(rf),'gnn':len(gnn),'active_seed_metrics':sum(map(len,runs.values())),'curve_summary':len(curves)},'note':'Derived assets; exact source CSVs retained. No training.'},indent=2)+'\n')
    print('Prepared 6 result tables and 5 vector plots; 39 matched active-learning runs.')

if __name__=='__main__':
    main()
