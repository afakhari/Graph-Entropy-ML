from pathlib import Path
import shutil, zipfile, hashlib, json, argparse, io
import pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import networkx as nx
parser=argparse.ArgumentParser(description="Build the NotebookLM sources from archived E36 evidence; no training.")
parser.add_argument("--repo",type=Path,required=True,help="Repository root")
parser.add_argument("--article",type=Path,required=True,help="Compiled E36 article PDF")
parser.add_argument("--out",type=Path,required=True,help="New output directory")
args=parser.parse_args()
w=args.repo/"paper"; p=args.repo/"research_evidence"/"raw"; d=args.out; f=d/"09_Verified_Figures"; data=d/"08_Data"
d.mkdir(parents=True,exist_ok=False); f.mkdir(); data.mkdir()
for src in Path(__file__).resolve().parent.iterdir():
 if src.is_file() and src.suffix in {".md",".txt",".py"}: shutil.copy(src,d/src.name)
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
manifest=json.loads((w/'generated/asset_manifest.json').read_text()); review=json.loads((w/'generated/review_manifest.json').read_text())
for name,h in manifest['source_sha256'].items():
 src=w/'data'/name; assert sha(src)==h; shutil.copy(src,data/name)
for name,h in review['source_sha256'].items(): assert sha(p/name)==h
shutil.copy(args.article,d/'00_Article_E36.pdf')
assert sha(p/'graph_evidence_complete.zip')==json.loads((args.repo/'research_evidence/archive_manifest.json').read_text())['research_evidence/raw/graph_evidence_complete.zip']['sha256']
shutil.copy(w/'generated/review_manifest.json',data/'review_manifest.json')
shutil.copy(w/'references.bib',data/'references.bib')
colors=['#183249','#167A80','#AD634D','#697B8B']; plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#183249','text.color':'#183249','axes.titleweight':'bold','figure.facecolor':'white','axes.grid':True,'grid.alpha':.22,'axes.axisbelow':True})
from matplotlib.backends.backend_pdf import PdfPages
pdf=PdfPages(d/'07_Figure_Atlas.pdf')
def save(fig,name):
 fig.tight_layout(); fig.savefig(f/(name+'.png'),dpi=200,bbox_inches='tight'); pdf.savefig(fig,bbox_inches='tight'); plt.close(fig)
rf=pd.read_csv(data/'entropy_feature_ablation.csv'); gnn=pd.read_csv(data/'gnn_entropy_comparison.csv'); cur=pd.read_csv(data/'learning_curves.csv')
fig,ax=plt.subplots(figsize=(9,4.2)); labels=[]; gains=[]
for (s,t),g in rf.groupby(['split','target'],sort=False):
 v=g.set_index('features').mae; labels.append(s.title()+' / '+t.replace('_',' ')); gains.append(100*(1-v.normalized/v.base))
ax.barh(labels,gains,color=colors[1]); ax.invert_yaxis(); ax.set_xlim(0,11); ax.bar_label(ax.containers[0],fmt='%.2f%%',padding=5); ax.set_xlabel('Relative MAE reduction (%)'); ax.set_title('F01 | Normalized entropy: matched RF ablation (10,000 graphs)'); save(fig,'F01_RF_gain')
fig,axs=plt.subplots(1,2,figsize=(10,4.4));
for ax,t in zip(axs,['diameter','spectral_radius']):
 r=gnn[(gnn.family=='all')&(gnn.target==t)].iloc[0]; ax.bar(['GCN','GCN+SE','RF'],[r.plain_mae,r.entropy_mae,r.rf_mae],color=colors[:3]); ax.bar_label(ax.containers[0],fmt='%.3f',padding=3); ax.set_ylim(0,max(r.plain_mae,r.entropy_mae)*1.22); ax.set_title(t.replace('_',' ').title()); ax.set_ylabel('Test MAE')
fig.suptitle('F02 | Graph regression: same 120 test graphs, 15 epochs for GCNs',fontweight='bold'); save(fig,'F02_GNN_MAE')
for dataset,slug in [('Cora-ML','Cora'),('CiteSeer','CiteSeer')]:
 fig,ax=plt.subplots(figsize=(9,5));
 for m,col,label in zip(['random','structural_coverage','structural_entropy','community_coverage'],colors,['Random','Structural coverage','Structural entropy','Community coverage']):
  g=cur[(cur.dataset==dataset)&(cur.strategy==m)].sort_values('step'); assert list(g.step)==list(range(21)); ax.plot(g.step,100*g['mean'],color=col,label=label,lw=2,marker='o',ms=2.5); q=g.iloc[::5]; ax.errorbar(q.step,100*q['mean'],yerr=100*q['std'],fmt='none',ecolor=col,alpha=.5,capsize=3)
 ax.set(xlabel='Acquired nodes (excluding initial labels)',ylabel='Macro-F1 (%)',xlim=(0,20),ylim=(20,90),xticks=[0,5,10,15,20]); ax.legend(loc='lower right',fontsize=10); ax.set_title(f'F0{3 if slug=="Cora" else 4} | {dataset}: mean ± sample SD, 3 seeds'); save(fig,'F03_Cora_curve' if slug=='Cora' else 'F04_CiteSeer_curve')
rows=[]
for dataset,name,scale,final,auc in [('Cora-ML','matched_per_seed.csv',100,'final_mean','normalized_auc_mean'),('CiteSeer','citeseer_per_seed.csv',1,'final','aulc')]:
 x=pd.read_csv(data/name); x=x[x.metric=='macro_f1/test'];
 for method,g in x.groupby('strategy'):
  rows.append([dataset,method,len(g),g[auc].mean()*scale,g[auc].std()*scale,g[final].mean()*scale,g[final].std()*scale])
al=pd.DataFrame(rows,columns=['dataset','strategy','seeds','aulc_mean_pct','aulc_sample_sd_pp','final_mean_pct','final_sample_sd_pp']); al.to_csv(data/'active_summary.csv',index=False)
fig,axs=plt.subplots(1,2,figsize=(12,5),sharey=True)
for ax,dataset in zip(axs,['Cora-ML','CiteSeer']):
 x=al[al.dataset==dataset].set_index('strategy').loc[['random','structural_entropy','community_coverage','structural_coverage']]; ax.bar(range(4),x.aulc_mean_pct,yerr=x.aulc_sample_sd_pp,capsize=4,color=[colors[i] for i in [0,2,3,1]]); ax.set_xticks(range(4),['Random','Structural\nentropy','Community\ncoverage','Structural\ncoverage'],fontsize=9); ax.set_ylim(0,85); ax.set_title(dataset); ax.bar_label(ax.containers[-1],labels=[f'{v:.2f}' for v in x.aulc_mean_pct],padding=2,fontsize=10)
axs[0].set_ylabel('Macro-F1 AULC (%)'); fig.suptitle('F05 | Active learning: mean ± sample SD (3 matched seeds)',fontweight='bold'); save(fig,'F05_AL_AULC')
fig,axs=plt.subplots(1,2,figsize=(11,4.5),sharey=True)
for ax,dataset in zip(axs,['Cora-ML','CiteSeer']):
 x=[r for r in review['paired_auc'] if r['dataset']==dataset];
 for i,r in enumerate(x): ax.scatter([i-.12,i,i+.12],r['seed_differences'],c=colors[:3],s=45); ax.scatter(i,r['mean'],marker='D',c='black',s=40)
 ax.axhline(0,color='#697B8B',lw=1); ax.set_xticks(range(3),['Random','Structural\nentropy','Community\ncoverage']); ax.set_title(dataset)
axs[0].set_ylabel('Combined minus baseline (percentage points)'); fig.suptitle('F06 | Paired AULC differences; circles = seeds 42–44, diamond = mean',fontsize=12,fontweight='bold'); save(fig,'F06_Paired_AULC')
fig,ax=plt.subplots(figsize=(8,4.5)); v=review['spearman_n_m']; xx=np.arange(5); ax.bar(xx-.19,[v[k][0] for k in v],.38,label='With n',color=colors[0]); ax.bar(xx+.19,[v[k][1] for k in v],.38,label='With m',color=colors[1]); ax.axhline(0,color='gray',lw=.8); ax.set_xticks(xx,['H1','H2','e1','e2','e3']); ax.set_ylim(-1.1,1.15); ax.set_ylabel('Spearman correlation'); ax.legend(); ax.set_title('F07 | Entropy and graph size (10,000 graphs)'); save(fig,'F07_Normalization')
with zipfile.ZipFile(p/'gnn_final_evidence.zip') as outer:
 with zipfile.ZipFile(io.BytesIO(outer.read('results_gnn_demo_600.zip'))) as z: a=pd.read_csv(z.open('results_gnn_demo_600/predictions.csv'))
 with zipfile.ZipFile(io.BytesIO(outer.read('results_gnn_entropy_600.zip'))) as z: b=pd.read_csv(z.open('results_gnn_entropy_600/predictions.csv'))
assert list(a.id)==list(b.id) and len(a)==120
fig,ax=plt.subplots(figsize=(8,4.5)); out=pd.DataFrame({'id':a.id})
for t,c in zip(['diameter','spectral_radius'],colors):
 assert np.allclose(a[t],b[t]); delta=abs(a[t]-a['gnn_'+t])-abs(b[t]-b['gnn_'+t]); assert np.isclose(delta.mean(),review['paired_error'][t]['mean']); out[t+'_delta_abs_error']=delta; ax.step(np.sort(delta),np.arange(1,121)/120,where='post',label=t.replace('_',' ').title(),color=c,lw=2)
ax.axvline(0,color='gray',ls='--'); ax.set(xlabel='Absolute error (plain) − absolute error (entropy)',ylabel='Empirical cumulative fraction'); ax.legend(); ax.set_title('F08 | Paired GCN errors: positive Δ means improvement'); save(fig,'F08_Paired_Error'); out.to_csv(data/'paired_gnn_errors.csv',index=False)
with zipfile.ZipFile(p/'property_results_10000.zip') as z: graphs=pd.read_csv(z.open('property_results/graphs.csv')).set_index('id')
fig,axs=plt.subplots(2,3,figsize=(11,7));
for ax,r in zip(axs.flat,review['family_examples']):
 g=nx.from_graph6_bytes(graphs.loc[r['id'],'graph6'].encode()); assert len(g)==r['n'] and g.number_of_edges()==r['m']; nx.draw_networkx(g,pos=nx.spring_layout(g,seed=42),ax=ax,node_size=32,node_color=colors[1],edge_color='#879ba6',width=.7,with_labels=False); ax.set_title(f"{r['family'].upper()} | ID {r['id']} | n={r['n']}, m={r['m']}",fontsize=10); ax.axis('off')
fig.suptitle('F09 | Six actual corpus graphs (illustrative, not family averages)',fontweight='bold'); save(fig,'F09_Actual_Graphs')
# Controlled experiment: each graph/condition counted once.
with zipfile.ZipFile(p/'graph_evidence_complete.zip') as outer:
 with zipfile.ZipFile(io.BytesIO(outer.read('github-actions-artifact-17901392343.zip'))) as z: lab=pd.read_csv(z.open('label_results.csv'))
assert len(lab)==450
cols=['label_entropy','edge_homophily','adjusted_homophily','label_informativeness']
assert (lab.groupby(['seed','swap_fraction'])[cols].nunique()==1).all().all()
x=lab.drop_duplicates(['seed','swap_fraction']).groupby('swap_fraction')[cols].mean(); assert list(x.index)==[0,.25,.5,.75,1]; x.to_csv(data/'label_placement.csv')
fig,axs=plt.subplots(1,2,figsize=(11,4.4)); axs[0].plot(x.index,x.label_entropy,'o-',color='#697B8B'); axs[0].set(ylabel='Marginal label entropy (bits)',ylim=(0,1.1)); axs[1].plot(x.index,x.edge_homophily,'s-',label='Edge homophily',color='#183249'); axs[1].plot(x.index,x.label_informativeness,'o-',label='LI',color='#167A80'); axs[1].set(ylabel='Dimensionless metric',ylim=(0,1)); axs[1].legend();
for ax in axs: ax.set(xlabel='Swap parameter',xticks=x.index); ax.grid(alpha=.22); ax.spines[['top','right']].set_visible(False)
fig.suptitle('F10 | Controlled label placement (30 graphs; five conditions)',fontweight='bold'); save(fig,'F10_Label_Placement'); pdf.close()
rf=pd.read_csv(data/'entropy_feature_ablation.csv'); g=pd.read_csv(data/'gnn_entropy_comparison.csv'); a=pd.read_csv(data/'active_summary.csv'); review=json.loads((data/'review_manifest.json').read_text()); cl=pd.read_csv(data/'classical_comparison.csv')
def tab(df): return df.to_markdown(index=False,floatfmt='.4f')
s='# Verified numerical results — E36\n\nUse full CSVs for exact values; rounded values here are for slides. All metrics measured locally, no external benchmark figures.\n\n## RF ablation: MAE, 10,000 graphs\n'+tab(rf[['split','target','features','train','test','mae','r2']])+'\n\n## Matched GCN: 120 test graphs\n'+tab(g[g.family=='all'].drop(columns=['family']))+'\n\n## Active learning: Macro-F1 (%) mean and sample SD (percentage points), 3 seeds\n'+tab(a)+'\n\n## Paired AULC difference (combined minus baseline, percentage points)\n'+tab(pd.DataFrame([{'dataset':r['dataset'],'baseline':r['baseline'],'42':r['seed_differences'][0],'43':r['seed_differences'][1],'44':r['seed_differences'][2],'mean':r['mean'],'sample_SD':r['sample_sd']} for r in review['paired_auc']]))+'\n\n## Classical timing (seconds, 2000 graphs; excludes feature extraction)\n'+tab(cl)+'\n\n## Label placement (mean of 30 graphs)\n'+tab(x.reset_index())+'\n\nAll 21 curve points are in 08_Data/learning_curves.csv (mean and SD are fractions, multiply by 100 for percentages). Cora per-seed source fractions; CiteSeer per-seed source already percentages.\n'
(d/'03_Verified_Results.md').write_text(s,encoding='utf-8')
files={str(x.relative_to(d)):sha(x) for x in sorted(d.rglob('*')) if x.is_file()}
(d/'SHA256SUMS.json').write_text(json.dumps(files,indent=2)+'\n',encoding='utf-8')
print(f'Created {len(files)} files; 10 figures, no training.')
