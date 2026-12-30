"""Post-hoc checks/figures from the three original revision archives; no training.
Run: python derive_preparation.py --archives PATH --out PATH
Requires torch, numpy, pandas, scipy, matplotlib. Only load trusted archives.
"""
import argparse, hashlib, io, itertools, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from scipy.stats import t
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--archives',type=Path,required=True)
p.add_argument('--out',type=Path,required=True)
a=p.parse_args(); out=a.out; (out/'tables').mkdir(parents=True,exist_ok=True); (out/'figures').mkdir(exist_ok=True)
class Zip:
    def __init__(self,name):
        self.path=a.archives/(name+'.zip'); self.z=zipfile.ZipFile(self.path); assert self.z.testzip() is None
        self.root=name+'/'; self.n={x.replace('\\','/'):x for x in self.z.namelist()}; assert len(self.n)==len(self.z.namelist())
    def read(self,p): return self.z.read(self.n[self.root+p])
    def js(self,p): return json.loads(self.read(p))
    def csv(self,p): return pd.read_csv(io.BytesIO(self.read(p)))
    def records(self): return sorted(x[len(self.root):] for x in self.n if x.endswith('/completed.json'))
    def verify(self,p,h): assert hashlib.sha256(self.read(p)).hexdigest()==h,p
    def pt(self,p): return torch.load(io.BytesIO(self.read(p)),map_location='cpu',weights_only=True)

def save(df,name): df.to_csv(out/'tables'/f'{name}.csv',index=False)
def stats(v):
    v=np.asarray(v,dtype=float); n=len(v); m=v.mean(); sd=v.std(ddof=1); h=t.ppf(.975,n-1)*sd/n**.5
    return dict(n=n,mean=m,sd=sd,ci_low=m-h,ci_high=m+h,wins=int((v>1e-10).sum()),ties=int((abs(v)<=1e-10).sum()),signflip_p=sum(abs(np.mean(v*np.array(s)))>=abs(m)-1e-10 for s in itertools.product([-1,1],repeat=n))/2**n)
AL=Zip('results_matched_revision'); G=Zip('results_gnn_revision'); T=Zip('results_matched_timing_revision')
core=['random','degree_matched','structural_entropy','community_coverage','degree_coverage','structural_coverage']
methods=core+['age','predictive_entropy','feat_prop','graph_entropy_variation','ses_score_coverage','entropy_reduction_coverage','boundary_coverage','h1_coverage','hybrid_coverage']
curves=[]; budgets=[]; labels=[]; epoch=[]; nodes={}; fps={}; acq={}; splits=[]; pairs=[]
for f in AL.records():
    r=AL.js(f); q=r['audit']; d,m,s=r['dataset'],r['method'],r['seed']; k=(d,m,s); assert k not in acq; pre=f.rsplit('/',1)[0]+'/'
    for x in ['metrics','masks']:AL.verify(pre+q[x+'_path'],q[x+'_sha256'])
    mt=AL.pt(pre+q['metrics_path']); mask=AL.pt(pre+q['masks_path']); acq[k]=q['acquired'];
    if q['node_diagnostics']:
        nd=q['node_diagnostics']; AL.verify(pre+nd['path'],nd['sha256']); nodes[d,s]=AL.csv(pre+nd['path'])
    a_mask={x:torch.as_tensor(mask[x]).bool().flatten().numpy() for x in ['mask_train','mask_val','mask_test','mask_train_pool']}
    assert np.stack(list(a_mask.values())).sum(0).min()==1 and np.stack(list(a_mask.values())).sum(0).max()==1
    assert sorted(sum(q['acquired'],[]))==np.flatnonzero(a_mask['mask_train']).tolist()
    fp=(tuple(sorted(q['acquired'][0])),hashlib.sha256(a_mask['mask_val'].tobytes()).hexdigest(),hashlib.sha256(a_mask['mask_test'].tobytes()).hexdigest())
    assert fp==fps.setdefault((d,s),fp)
    if m=='random': splits.append([d,s,len(a_mask['mask_train']),*map(lambda x:int(a_mask[x].sum()),['mask_train','mask_val','mask_test','mask_train_pool']),len(q['acquired'][0])])
    dist=np.asarray([torch.as_tensor(x).tolist() for x in mt['acquired_class_distribution'][0]],float); K=dist.shape[1]; counts=np.rint(dist*np.arange(K,K+21)[:,None]).astype(int)
    assert np.allclose(dist,counts/np.arange(K,K+21)[:,None],atol=1e-7); assert (counts[0]==1).all(); assert (np.diff(counts,axis=0)>=0).all() and (np.diff(counts,axis=0).sum(axis=1)==1).all()
    for b in range(21):
        pr=counts[b]/counts[b].sum(); h=-(pr*np.log2(pr)).sum()/np.log2(K)
        assert np.isclose(float(mt['acquired_class_distribution_entropy'][0][b]),h*np.log(K),atol=1e-6)
        labels.append([d,m,s,b,h,counts[b].min(),counts[b].max(),int((counts[b]>1).sum()),'|'.join(map(str,counts[b]))])
    for metric in ['macro_f1/test','accuracy/test']:
        v=np.asarray(mt[metric][0],float)*100; assert len(v)==21 and np.allclose(v,np.array(q['curves'][metric])*100,atol=1e-8)
        curves.extend([d,m,s,metric,b,y] for b,y in enumerate(v))
        for b in [5,10,15,20]: budgets.append([d,m,s,metric,b,(v[:b]+v[1:b+1]).mean()/2,v[b],v[b]-v[0]])
    for i,(n,b,h) in enumerate(zip(q['training_epochs'],q['best_epochs'],mt['epoch_history/loss/val'][0])):
        vals=np.asarray(h,float); best=np.inf; idx=0
        for j,v in enumerate(vals,1):
            if v<best-.001: best=v; idx=j
        assert idx==b and len(vals)==n
        epoch.append([d,m,s,i,n,b,int(np.argmin(vals)+1)])
assert len(acq)==150 and set(acq)==set(itertools.product(['cora_ml','citeseer'],methods,range(42,47))) and len(nodes)==10
cv=pd.DataFrame(curves,columns=['dataset','method','seed','metric','step','pct']); bu=pd.DataFrame(budgets,columns=['dataset','method','seed','metric','budget','aulc_pct','final_pct','gain_from_initial_pp']); la=pd.DataFrame(labels,columns=['dataset','method','seed','budget','normalized_train_label_entropy','min_class_count','max_class_count','classes_with_extra_label','class_counts']); ep=pd.DataFrame(epoch,columns=['dataset','method','seed','step','epochs','accepted_best_epoch','literal_min_val_epoch']);
assert cv[cv.step==0].groupby(['dataset','seed','metric']).pct.nunique().eq(1).all()
save(pd.DataFrame(splits,columns=['dataset','seed','nodes','final_train','val','test','remaining_pool','initial']),'split_counts');save(bu,'budget_per_seed');save(la,'label_coverage_per_seed');save(ep,'epochs_per_fit')
bs=bu.groupby(['dataset','method','metric','budget'])[['aulc_pct','final_pct','gain_from_initial_pp']].agg(['mean','std']);bs.columns=['_'.join(x) for x in bs.columns];bs=bs.reset_index();save(bs,'budget_summary')
ls=la[la.budget==20].groupby(['dataset','method'])[['normalized_train_label_entropy','min_class_count','max_class_count','classes_with_extra_label']].agg(['mean','std']);ls.columns=['_'.join(x) for x in ls.columns];ls=ls.reset_index();save(ls,'label_coverage_final_summary')
for (d,metric,b),g in bu.groupby(['dataset','metric','budget']):
    w=g.pivot(index='seed',columns='method',values='aulc_pct')
    for x,y in [('structural_coverage','random'),('structural_coverage','degree_coverage'),('structural_coverage','community_coverage'),('structural_coverage','structural_entropy'),('hybrid_coverage','random'),('hybrid_coverage','structural_coverage')]:pairs.append(dict(dataset=d,metric=metric,budget=b,contrast=x+' - '+y,**stats(w[x]-w[y])))
pc=pd.DataFrame(pairs);save(pc,'budget_paired_contrasts')
# Post-hoc overlap: compare sets (not query order), and class entropy is not predictive entropy.
ov=[]
for (d,s),g in nodes.items():
    assert len(g)==(2810 if d=='cora_ml' else 1681)
    for x,y in [('structural_coverage','degree_coverage'),('structural_coverage','ses_score_coverage'),('structural_entropy','degree_matched'),('h1_coverage','degree_coverage')]:
        u=sum(acq[d,x,s][1:],[]); v=sum(acq[d,y,s][1:],[]); assert len(u)==len(v)==20
        ov.append([d,s,x,y,len(set(u)&set(v)),sum(i==j for i,j in zip(u,v))])
ov=pd.DataFrame(ov,columns=['dataset','seed','method_a','method_b','set_overlap_of_20','same_step_of_20']);save(ov,'query_overlap')
# Graph-level errors: corpus generator cycles six families by ID (benchmark.py).
families=['er','ba','ws','sbm','tree','geometric']; pred=[]; hist=[]
for s in range(42,47):
    a0,b0=f'seed_{s}/plain/',f'seed_{s}/entropy/'
    for z in [a0,b0]:
        for n,h in G.js(z+'completed.json')['hashes'].items(): G.verify(z+n,h)
        h=G.csv(z+'epoch_history.csv'); assert h.epoch.tolist()==list(range(1,201)); h['seed']=s; h['arm']=z.split('/')[1]; hist.append(h)
    assert G.js(a0+'splits.json')==G.js(b0+'splits.json')
    aa=G.csv(a0+'predictions.csv');bb=G.csv(b0+'predictions.csv'); q=aa.merge(bb,on='id',suffixes=('_plain','_entropy'),validate='one_to_one'); assert len(q)==120
    for target in ['diameter','spectral_radius']:
        assert np.allclose(q[target+'_plain'],q[target+'_entropy']) and np.allclose(q['rf_'+target+'_plain'],q['rf_'+target+'_entropy'])
        for r in q.itertuples():
            v=r._asdict(); y=v[target+'_plain']; plain=abs(y-v['gnn_'+target+'_plain']); ent=abs(y-v['gnn_'+target+'_entropy']); rf=abs(y-v['rf_'+target+'_plain']); pred.append([s,r.id,families[r.id%6],target,y,plain,ent,rf,plain-ent])
pr=pd.DataFrame(pred,columns=['seed','graph_id','family','target','actual','plain_abs_error','entropy_abs_error','rf_abs_error','entropy_improvement']);save(pr,'regression_paired_graph_errors')
rg=pr.groupby(['seed','family','target']).agg(n_test=('graph_id','size'),plain_mae=('plain_abs_error','mean'),entropy_mae=('entropy_abs_error','mean'),rf_mae=('rf_abs_error','mean'),improvement=('entropy_improvement','mean'),win_fraction=('entropy_improvement',lambda v:(v>0).mean())).reset_index();save(rg,'regression_family_per_seed')
rs=rg.groupby(['family','target']).agg(n_seeds=('seed','nunique'),mean_test_graphs=('n_test','mean'),plain_mae=('plain_mae','mean'),entropy_mae=('entropy_mae','mean'),rf_mae=('rf_mae','mean'),mean_paired_improvement=('improvement','mean'),sd_paired_improvement=('improvement','std'),mean_win_fraction=('win_fraction','mean'),wins_seed=('improvement',lambda v:(v>0).sum())).reset_index();save(rs,'regression_family_summary')
wr=pr.groupby(['seed','target']).agg(improvement=('entropy_improvement','mean'),median=('entropy_improvement','median'),improved=('entropy_improvement',lambda v:(v>0).sum()),worsened=('entropy_improvement',lambda v:(v<0).sum()),n_test=('graph_id','size')).reset_index();save(wr,'regression_graph_win_summary')
hist=pd.concat(hist,ignore_index=True);save(hist,'regression_history')
bt=T.csv('selection_timing_per_repeat.csv');assert len(bt)==360 and bt.eligible.all() and bt.sequence_match.all(); bt['cold_share']=bt.cold_wall_ms/bt.total_wall_ms;bt['remaining_per_query_ms']=bt.warm_total_wall_ms/19
bt_seed=bt.groupby(['dataset','method','seed'])[['cold_share','remaining_per_query_ms','total_wall_ms','cold_wall_ms','warm_total_wall_ms']].median().reset_index();save(bt_seed,'selection_timing_seed_medians'); ts=bt_seed.groupby(['dataset','method']).median(numeric_only=True).drop(columns='seed').reset_index();save(ts,'selection_timing_median')
# Reusable vector/PNG plots, core only except explicit exploratory plots; sample SD shading, not confidence bands.
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':140,'savefig.bbox':'tight'})
colors={'random':'#777777','degree_matched':'#be8558','structural_entropy':'#8c69a6','community_coverage':'#4a83a8','degree_coverage':'#ca9836','structural_coverage':'#087f83','hybrid_coverage':'#4067a6'}
names={'random':'Random','degree_matched':'Degree','structural_entropy':'Structural entropy','community_coverage':'Community coverage','degree_coverage':'Degree coverage','structural_coverage':'Structural coverage','hybrid_coverage':'Hybrid'}
def emit(fig,name):
    for ext in ['pdf','png']: fig.savefig(out/'figures'/f'{name}.{ext}',dpi=200)
    plt.close(fig)
for metric in ['macro_f1/test','accuracy/test']:
    fig,axs=plt.subplots(1,2,figsize=(11,4),sharey=True)
    for ax,d in zip(axs,['cora_ml','citeseer']):
        for m in core:
            w=cv[(cv.dataset==d)&(cv.metric==metric)&(cv.method==m)].groupby('step').pct.agg(['mean','std'])
            ax.plot(w.index,w['mean'],label=names[m],color=colors[m],lw=2 if m=='structural_coverage' else 1.35)
            if m in ['structural_coverage','random']: ax.fill_between(w.index,w['mean']-w['std'],w['mean']+w['std'],alpha=.10,color=colors[m])
        ax.set(title='Cora-ML' if d=='cora_ml' else 'CiteSeer',xlabel='Additional queried labels',xticks=[0,5,10,15,20]);ax.grid(alpha=.2)
    axs[0].set_ylabel(('Macro-F1' if metric.startswith('macro') else 'Accuracy')+' (%)');handles,labels_=axs[0].get_legend_handles_labels();fig.legend(handles,labels_,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,-.06));fig.subplots_adjust(bottom=.19);emit(fig,metric.replace('/test','')+'_core_curves')
fig,axs=plt.subplots(1,2,figsize=(10,4),sharey=True)
for ax,d in zip(axs,['cora_ml','citeseer']):
    for contrast,c in [('structural_coverage - random','#077f83'),('structural_coverage - degree_coverage','#c28737'),('structural_coverage - community_coverage','#5874a6')]:
        q=pc[(pc.dataset==d)&(pc.metric=='macro_f1/test')&(pc.contrast==contrast)].sort_values('budget');ax.errorbar(q.budget,q['mean'],yerr=[q['mean']-q.ci_low,q.ci_high-q['mean']],marker='o',capsize=3,label=contrast.split(' - ')[1].replace('_',' '),color=c)
    ax.axhline(0,color='grey',ls='--');ax.set(title=d,xlabel='Prefix query budget',xticks=[5,10,15,20]);ax.grid(alpha=.2)
axs[0].set_ylabel('Paired Macro-F1 AULC difference (pp)');axs[1].legend(frameon=False,fontsize=8);emit(fig,'budget_paired_effects')
fig,axs=plt.subplots(1,2,figsize=(10,4),sharey=True)
for ax,d in zip(axs,['cora_ml','citeseer']):
    for m in core+['hybrid_coverage']:
        w=la[(la.dataset==d)&(la.method==m)].groupby('budget').normalized_train_label_entropy.mean();ax.plot(w.index,w,label=names[m],color=colors[m])
    ax.set(title=d,xlabel='Additional queried labels',ylim=(.4,1.02),xticks=[0,5,10,15,20]);ax.grid(alpha=.2)
axs[0].set_ylabel('Normalized entropy of training labels');fig.legend(*axs[0].get_legend_handles_labels(),loc='lower center',ncol=4,frameon=False,bbox_to_anchor=(.5,-.08));fig.subplots_adjust(bottom=.18);emit(fig,'observed_label_balance')
fig,axs=plt.subplots(1,2,figsize=(11,4))
for ax,target in zip(axs,['diameter','spectral_radius']):
    w=rs[rs.target==target].set_index('family').loc[families];x=np.arange(len(w));
    for j,(c,n) in enumerate([('plain_mae','GCN'),('entropy_mae','GCN+entropy'),('rf_mae','RF')]):ax.bar(x+(j-1)*.25,w[c],width=.24,label=n)
    ax.set(title=target.replace('_',' '),ylabel='MAE (seed-averaged)',xticks=x,xticklabels=families);ax.grid(axis='y',alpha=.2)
axs[1].legend(frameon=False);emit(fig,'regression_by_family')
fig,ax=plt.subplots(figsize=(7,4))
for arm,col in [('plain','#68788c'),('entropy','#087f83')]:
    g=hist[hist.arm==arm].groupby('epoch').val_mse_standardized.mean();
    for _,one in hist[hist.arm==arm].groupby('seed'): ax.plot(one.epoch,one.val_mse_standardized,color=col,alpha=.17,lw=.65)
    ax.plot(g.index,g,label=arm,color=col,lw=2)
ax.set(yscale='log',xlabel='Epoch',ylabel='Validation standardized MSE',title='Five paired regression seeds');ax.grid(alpha=.2);ax.legend(frameon=False);emit(fig,'regression_convergence')
fig,axs=plt.subplots(1,2,figsize=(11,4),sharey=True)
for ax,d in zip(axs,['cora_ml','citeseer']):
    w=ts[ts.dataset==d].set_index('method').loc[core+['hybrid_coverage']];x=np.arange(len(w)); ax.scatter(w.cold_wall_ms,x-.12,label='Cold/first query',marker='o');ax.scatter(w.warm_total_wall_ms,x+.12,label='Remaining 19',marker='s');ax.set(xscale='log',title=d,yticks=x,yticklabels=[names[m] for m in w.index]);ax.invert_yaxis();ax.grid(axis='x',alpha=.2)
for ax in axs: ax.set_xlabel('Median wall time (ms, log scale)')
axs[1].legend(frameon=False,fontsize=8,loc='lower right');emit(fig,'selection_timing')
fig,axs=plt.subplots(1,2,figsize=(10,4),sharex=True,sharey=True)
for ax,d in zip(axs,['cora_ml','citeseer']):
    ax.hist(ep[ep.dataset==d].epochs,bins=np.arange(50,312,10));ax.axvline(100,ls='--',color='#b25546',label='Previous cap');ax.axvline(300,ls=':',color='black',label='New cap');ax.set(title=d,xlabel='Actual epochs per fit');ax.grid(axis='y',alpha=.2)
axs[0].set_ylabel('Fit count');axs[1].legend(frameon=False);emit(fig,'classification_epochs')
# Diagnostics are tied to the original graph and fixed partition (one file per seed).
score_rows=[]; profile_rows=[]
for (d,s),g in nodes.items():
    W=g.degree.sum(); volumes=g.groupby('community').degree.transform('sum'); x=g.degree/W
    assert (x<1/np.e).all() and (x>0).all()
    hh=x*np.log2(W/g.degree); ss=x*np.log2(volumes/g.degree)+(g.boundary/W)*np.log2(W/volumes)
    assert np.allclose(g.h1,hh,atol=1e-10) and np.allclose(g.structural,ss,atol=1e-10)
    assert np.allclose(g.reduction,hh-ss,atol=1e-10) and np.allclose(g.ses,ss+x*np.log2(g.degree),atol=1e-10)
    score_rows.append([d,s,len(g),g.community.nunique(),int(W/2),float(x.max()),float(hh.sum()),float(ss.sum()),g.degree.corr(g.structural,method='spearman')])
    for m in methods:
        q=g.set_index('node').loc[sum(acq[d,m,s][1:],[])]
        profile_rows.append([d,m,s,q.community.nunique(),q.degree.mean(),q.boundary.mean()])
scores=pd.DataFrame(score_rows,columns=['dataset','seed','nodes','communities','edges','max_degree_fraction','h1_bits','h2_bits','spearman_degree_structural']);save(scores,'verified_graph_score_diagnostics')
profiles=pd.DataFrame(profile_rows,columns=['dataset','method','seed','communities_touched','mean_degree','mean_external_degree']);save(profiles,'verified_selected_profiles')
fig,axs=plt.subplots(1,2,figsize=(10,4))
for ax,d in zip(axs,['cora_ml','citeseer']):
    g=nodes[d,42]; ax.scatter(g.degree,g.structural,s=8,alpha=.35);ax.set(title=d,xscale='log',yscale='log',xlabel='Degree',ylabel='Structural contribution (bits)');ax.grid(alpha=.2)
    ax.text(.05,.94,f"Spearman = {g.degree.corr(g.structural,method='spearman'):.3f}",transform=ax.transAxes,va='top')
emit(fig,'degree_structural_relationship')
fig,axs=plt.subplots(1,2,figsize=(10,4),sharey=True)
for ax,d in zip(axs,['cora_ml','citeseer']):
    q=profiles[profiles.dataset==d].groupby('method').communities_touched.agg(['mean','std']).loc[core+['hybrid_coverage']];x=np.arange(len(q));ax.bar(x,q['mean'],yerr=q['std'],capsize=3,color=[colors[m] for m in q.index]);ax.set(title=d,xticks=x,xticklabels=[names[m] for m in q.index],ylim=(0,25));ax.tick_params(axis='x',rotation=48);ax.grid(axis='y',alpha=.2)
axs[0].set_ylabel('Distinct communities among 20 queries');emit(fig,'community_coverage_profiles')
# An explicitly didactic P4 example, not an empirical benchmark.
fig,ax=plt.subplots(figsize=(7,2.5)); ax.set_xlim(-.8,3.8);ax.set_ylim(-.75,.9);ax.axis('off')
for left,fc in [(-.45,'#e2f0f3'),(1.55,'#f6ecd7')]: ax.add_patch(plt.Rectangle((left,-.36),1.9,.88,color=fc,zorder=0))
for i in range(3): ax.plot([i,i+1],[.08,.08],color='#666',lw=2,ls='--' if i==1 else '-')
for i,(d,b) in enumerate([(1,0),(2,1),(2,1),(1,0)]):
    val=d/6*np.log2(3/d)+b/6*np.log2(2);ax.scatter(i,.08,s=600,color='#137c80',zorder=3);ax.text(i,.08,str(i+1),ha='center',va='center',color='white',weight='bold');ax.text(i,-.25,f"d={d}, b={b}",ha='center',fontsize=9);ax.text(i,-.52,f"s={val:.4f}",ha='center',fontsize=9)
ax.text(.5,.66,'Community 1: W_C=3',ha='center');ax.text(2.5,.66,'Community 2: W_C=3',ha='center');ax.set_title('Illustrative path P4: W=6; H1=1.9183, H2=1.2516 bits',fontsize=10);emit(fig,'worked_entropy_example')

manifest={z.path.name:hashlib.file_digest(z.path.open('rb'),'sha256').hexdigest() for z in (AL,G,T)}
(out/'source_hashes.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Verified',len(acq),'AL runs;',len(ep),'fits;',len(pr),'paired target-graph observations;',len(bt),'benchmark repeats.')
print('Budget-prefix contrasts (Macro-F1 AULC)');print(pc[(pc.metric=='macro_f1/test') & pc.contrast.isin(['structural_coverage - degree_coverage','structural_coverage - random','hybrid_coverage - random'])][['dataset','budget','contrast','mean','wins']].round(3).to_string(index=False))
print('Final label balance');print(ls[ls.method.isin(core+['hybrid_coverage'])][['dataset','method','normalized_train_label_entropy_mean','classes_with_extra_label_mean','min_class_count_mean']].round(3).to_string(index=False))
print('Regression family');print(rs.round(3).to_string(index=False));print('Regression graph wins');print(wr.round(3).to_string(index=False));print('Timing');print(ts[ts.method=='structural_coverage'].to_string(index=False));print('Query overlap');print(ov.groupby(['dataset','method_a','method_b'])[['set_overlap_of_20','same_step_of_20']].mean().to_string());print('Early-stop accepted != literal min',int((ep.accepted_best_epoch!=ep.literal_min_val_epoch).sum()));print('Epochs',ep.epochs.sum(),(ep.epochs>100).sum(),(ep.epochs==300).sum())
