"""Generate the two added scientific figures from archived secondary analyses."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'figure.dpi':160})
colors=['#186a92','#a24d36']; names={'cora_ml':'Cora-ML','citeseer':'CiteSeer'}
f=pd.read_csv(p/'extended_evidence/segment_summary.csv')
f=f[(f.metric=='macro_f1/test')&f.contrast.isin(['structural_coverage - random','structural_coverage - degree_coverage'])]
fig,axs=plt.subplots(1,2,figsize=(9.2,3.45),sharey=True,layout='constrained')
for ax,(d,lab) in zip(axs,names.items()):
    for i,(contrast,label) in enumerate([('structural_coverage - random','Structural coverage − random'),('structural_coverage - degree_coverage','Structural coverage − degree coverage')]):
        q=f[(f.dataset==d)&(f.contrast==contrast)].sort_values('start')
        ax.errorbar(np.arange(4)+(-.08 if i==0 else .08),q['mean'],yerr=q['std'],color=colors[i],marker=('o','s')[i],capsize=3,lw=1.6,label=label)
    ax.axhline(0,color='.45',lw=.9,ls='--');ax.set_xticks(range(4),['0–5','5–10','10–15','15–20']);ax.set_title(lab);ax.set_xlabel('Additional-label interval');ax.grid(axis='y',alpha=.18)
axs[0].set_ylabel('Mean paired macro-F1 difference (pp)');axs[0].legend(loc='upper left',fontsize=8,frameon=False);fig.savefig(p/'figures/segment_effects.pdf',bbox_inches='tight');plt.close(fig)
f=pd.read_csv(p/'extended_evidence/selection_tradeoff.csv')
short={'random':'Random','degree_matched':'Degree','graph_entropy_variation':'Entropy variation','ses_score_coverage':'SES-style cov.','degree_coverage':'Degree cov.','hybrid_coverage':'Hybrid','structural_coverage':'Structural cov.','structural_entropy':'Structural entropy','community_coverage':'Community cov.','entropy_reduction_coverage':'Reduction cov.','boundary_coverage':'Boundary cov.'}
fig,axs=plt.subplots(1,2,figsize=(9.2,3.65),layout='constrained',sharey=False)
for ax,(d,lab) in zip(axs,names.items()):
    q=f[f.dataset==d].copy();q['seconds']=q.median_selection_ms/1000;n=q[q.pareto].sort_values('seconds');r=q[~q.pareto]
    ax.scatter(r.seconds,r.mean_macro_f1_aulc_pct,facecolor='.75',edgecolor='.4',s=32,label='Other policies',zorder=3)
    ax.plot(n.seconds,n.mean_macro_f1_aulc_pct,color='#186a92',marker='o',lw=1.6,label='Nondominated points',zorder=4)
    for row in n.itertuples():
        # Label frontier methods only; use leader line for crowded CiteSeer points.
        offsets={'random':(4,7),'degree_matched':(4,7),'graph_entropy_variation':(3,7),'ses_score_coverage':(-4,8) if d=='cora_ml' else (-8,-20),'degree_coverage':(-8,-18),'hybrid_coverage':(-4,9)}
        dx,dy=offsets[row.method]; ax.annotate(short[row.method],(row.seconds,row.mean_macro_f1_aulc_pct),xytext=(dx,dy),textcoords='offset points',fontsize=8,ha='right' if dx<0 else 'left',arrowprops=dict(arrowstyle='-',lw=.6,color='.4'))
    ax.set_xscale('log');ax.set_xlabel('Median total selection time (s)');ax.set_title(lab);ax.grid(alpha=.15);ax.margins(x=.16,y=.27)
axs[0].set_ylabel('Mean macro-F1 AULC (%)');axs[1].set_ylabel('Mean macro-F1 AULC (%)');axs[0].legend(loc='lower right',fontsize=8,frameon=False);fig.savefig(p/'figures/selection_tradeoff.pdf',bbox_inches='tight');plt.close(fig)
