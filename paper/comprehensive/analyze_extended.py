"""Descriptive secondary analysis of audited revision data. No fitting or policy tuning.
Run derive_preparation.py first, then python analyze_extended.py --prepared ... --curves ... --out ...
The curves file is learning_curves_per_seed.csv from the independent archive audit.
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--prepared',type=Path,required=True);p.add_argument('--curves',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
source=p.add_mutually_exclusive_group();source.add_argument('--corpus-zip',type=Path);source.add_argument('--corpus-table',type=Path,default=Path(__file__).resolve().parent/'extended_evidence'/'corpus_subset_structure.csv')
a=p.parse_args(); a.out.mkdir(parents=True,exist_ok=True)
def read(name): return pd.read_csv(a.prepared/'tables'/f'{name}.csv')
def save(rows,name):
    df=pd.DataFrame(rows); df.to_csv(a.out/f'{name}.csv',index=False); return df
b=read('budget_per_seed'); core=b[(b.budget==20)&(b.metric=='macro_f1/test')]; assert len(core)==150
keys=['dataset','method','seed']; assert not core.duplicated(keys).any()
cv=pd.read_csv(a.curves); assert len(cv)==6300 and not cv.duplicated(keys+['metric','step']).any()
# Cross-check full curves against independently regenerated raw prefix statistics.
for k,g in cv.groupby(keys+['metric']):
    v=g.sort_values('step').pct.to_numpy(); assert len(v)==21
    q=b[(b.dataset==k[0])&(b.method==k[1])&(b.seed==k[2])&(b.metric==k[3])]
    for r in q.itertuples(): assert np.isclose((v[:r.budget]+v[1:r.budget+1]).mean()/2,r.aulc_pct,atol=1e-10,rtol=0)
contrasts=[('structural_coverage','random'),('structural_coverage','community_coverage'),('structural_coverage','degree_coverage'),('structural_coverage','structural_entropy'),('hybrid_coverage','random'),('degree_coverage','random')]
loo=[]; ranks=[]; pair=[]; phases=[]; assoc=[]; trade=[]
for d,g in core.groupby('dataset'):
    w=g.pivot(index='seed',columns='method',values='aulc_pct'); assert w.shape==(5,15)
    assert np.array_equal(w.h1_coverage,w.degree_coverage)
    # Keep H1 in complete performance tables but remove duplicate from rank calculation.
    r=w.drop(columns='h1_coverage').rank(axis=1,ascending=False,method='average')
    for m in r:
        v=r[m];ranks.append(dict(dataset=d,method=m,mean_rank=v.mean(),median_rank=v.median(),best_rank=v.min(),worst_rank=v.max(),top3=(v<=3).sum(),rank1=(v==1).sum()))
    for x,y in contrasts:
        delta=w[x]-w[y]; z=[delta.drop(i).mean() for i in delta.index];
        loo.append(dict(dataset=d,contrast=x+' - '+y,mean_pp=delta.mean(),min_loo_pp=min(z),max_loo_pp=max(z),positive_loo=sum(v>0 for v in z),paired_dz=delta.mean()/delta.std(ddof=1)))
        for s in delta.index: pair.append(dict(dataset=d,contrast=x+' - '+y,seed=s,delta_pp=delta[s],loo_mean_pp=delta.drop(s).mean()))
    for (metric,s),gg in cv[cv.dataset==d].groupby(['metric','seed']):
        q=gg.pivot(index='step',columns='method',values='pct')
        for x,y in contrasts:
            delta=q[x]-q[y]
            for lo,hi in [(0,5),(5,10),(10,15),(15,20)]:
                v=delta.loc[lo:hi].to_numpy(); phases.append(dict(dataset=d,metric=metric,seed=s,contrast=x+' - '+y,start=lo,end=hi,segment_mean_pp=(v[:-1]+v[1:]).mean()/2,end_difference_pp=v[-1]))
    # Across policies within each seed: descriptive correlations, not pooled hypothesis tests.
    la=read('label_coverage_per_seed'); la=la[(la.dataset==d)&(la.budget==20)&(la.method!='h1_coverage')];
    for s in range(42,47):
        t=g[(g.seed==s)&(g.method!='h1_coverage')].merge(la[la.seed==s],on=keys,validate='one_to_one');assert len(t)==14
        for outcome in ['aulc_pct','final_pct']:
            for feature in ['normalized_train_label_entropy','classes_with_extra_label']:
                assoc.append(dict(dataset=d,seed=s,outcome=outcome,feature=feature,spearman=spearmanr(t[outcome],t[feature]).statistic))
    # Empirical Pareto set for mean macro-F1 AULC vs median total time (only model-free methods).
    t=read('selection_timing_median'); t=t[(t.dataset==d)&(t.method!='h1_coverage')];t=t.merge(g.groupby('method',as_index=False).aulc_pct.mean(),on='method',validate='one_to_one');assert len(t)==11
    for q in t.itertuples():
        dominates=(t.total_wall_ms<=q.total_wall_ms)&(t.aulc_pct>=q.aulc_pct)&((t.total_wall_ms<q.total_wall_ms)|(t.aulc_pct>q.aulc_pct))
        trade.append(dict(dataset=d,method=q.method,mean_macro_f1_aulc_pct=q.aulc_pct,median_selection_ms=q.total_wall_ms,pareto=not dominates.any(),dominated_by='|'.join(t.loc[dominates,'method'])))
lo=save(loo,'leave_one_seed_out');ra=save(ranks,'rank_stability');save(pair,'paired_seed_sensitivity');ph=save(phases,'segment_per_seed');phs=ph.groupby(['dataset','metric','contrast','start','end']).segment_mean_pp.agg(['mean','std']).reset_index();phs.to_csv(a.out/'segment_summary.csv',index=False);asr=save(assoc,'label_performance_association_per_seed');ass=asr.groupby(['dataset','outcome','feature']).spearman.agg(['median','min','max']).reset_index();ass.to_csv(a.out/'label_performance_association_summary.csv',index=False);tr=save(trade,'selection_tradeoff');
# Regression distribution: summaries per seed, then average across seeds. Reused test IDs retained as paired appearances.
pr=read('regression_paired_graph_errors'); assert len(pr)==1200 and not pr.duplicated(['seed','graph_id','target']).any()
rows=[]; bands=[]; quant=[]
for (s,target),g in pr.groupby(['seed','target']):
    assert len(g)==120
    for arm in ['plain','entropy','rf']:
        v=g[arm+'_abs_error'];rows.append(dict(seed=s,target=target,arm=arm,mae=v.mean(),median_abs_error=v.median(),p90_abs_error=v.quantile(.9),max_abs_error=v.max()))
    for name,sel in [('lower',g.actual<=g.actual.median()),('upper',g.actual>g.actual.median())]:
        x=g[sel]; bands.append(dict(seed=s,target=target,band=name,cutoff=g.actual.median(),n=len(x),plain_mae=x.plain_abs_error.mean(),entropy_mae=x.entropy_abs_error.mean(),improvement=x.entropy_improvement.mean()))
    imp=g.entropy_improvement; quant.append(dict(seed=s,target=target,median_improvement=imp.median(),q10_improvement=imp.quantile(.1),q90_improvement=imp.quantile(.9),mean_improvement=imp.mean(),improved_fraction=(imp>0).mean()))
rd=save(rows,'regression_error_distribution_per_seed');rd.groupby(['target','arm'])[['mae','median_abs_error','p90_abs_error','max_abs_error']].agg(['mean','std']).to_csv(a.out/'regression_error_distribution_summary.csv');rb=save(bands,'regression_target_band_per_seed');rb.groupby(['target','band'])[['plain_mae','entropy_mae','improvement','n']].mean().to_csv(a.out/'regression_target_band_summary.csv');save(quant,'regression_paired_error_quantiles');
print('LOO\n',lo.to_string(index=False));print('RANKS\n',ra.sort_values(['dataset','mean_rank']).to_string(index=False));print('PHASES\n',phs[(phs.metric=='macro_f1/test')&phs.contrast.isin(['structural_coverage - random','structural_coverage - degree_coverage'])].to_string(index=False));print('ASSOCIATIONS\n',ass.to_string(index=False));print('PARETO\n',tr[tr.pareto].to_string(index=False));print('REGRESSION\n',rd.groupby(['target','arm'])[['mae','median_abs_error','p90_abs_error','max_abs_error']].mean().to_string());print('BANDS\n',rb.groupby(['target','band'])[['plain_mae','entropy_mae','improvement','n']].mean().to_string())
# Corpus metadata: the first 600 records of the original graph corpus, joined by ID.
# The CSV supplied here was extracted from the pinned repository ZIP whose archive
# SHA-256 is recorded in the GCN settings and historical manifest. If the ZIP is
# available, independently extract the same fields and verify the archive hash.
import zipfile,hashlib
corpus_path=a.out/'corpus_subset_structure.csv'
if a.corpus_zip:
    assert hashlib.sha256(a.corpus_zip.read_bytes()).hexdigest()=='c223453eef167e5e2f33fc3d000c105dc151f7d08bb6296958643ac4db8d4c37'
    with zipfile.ZipFile(a.corpus_zip) as z:
        assert z.testzip() is None
        with z.open('property_results/graphs.csv') as f: corpus=pd.read_csv(f,nrows=600,usecols=['id','n','m']).rename(columns={'id':'graph_id'})
    corpus['density']=2*corpus.m/(corpus.n*(corpus.n-1))
else:
    corpus=pd.read_csv(a.corpus_table)
corpus.to_csv(corpus_path,index=False)
if corpus_path.exists():
    corpus=pd.read_csv(corpus_path);assert len(corpus)==600 and corpus.graph_id.tolist()==list(range(600));assert np.allclose(corpus.density,2*corpus.m/(corpus.n*(corpus.n-1)))
    p2=pr.merge(corpus,on='graph_id',validate='many_to_one'); assert len(p2)==1200
    bounds=[]; srows=[]; crows=[]
    for feature in ['n','density']:
        cut=corpus[feature].median();bounds.append(dict(feature=feature,cutoff=cut,definition='lower <= full 600-graph corpus median; upper > median'))
        for (seed,target),g in p2.groupby(['seed','target']):
            crows.append(dict(seed=seed,target=target,feature=feature,spearman=spearmanr(g[feature],g.entropy_improvement).statistic))
            for band,mask in [('lower',g[feature]<=cut),('upper',g[feature]>cut)]:
                t=g[mask];assert len(t)>0;srows.append(dict(seed=seed,target=target,feature=feature,band=band,n_test=len(t),plain_mae=t.plain_abs_error.mean(),entropy_mae=t.entropy_abs_error.mean(),rf_mae=t.rf_abs_error.mean(),improvement=t.entropy_improvement.mean()))
    save(bounds,'regression_structure_cutoffs'); ss=save(srows,'regression_structure_band_per_seed'); sm=ss.groupby(['feature','target','band'])[['n_test','plain_mae','entropy_mae','rf_mae','improvement']].mean().reset_index();sm.to_csv(a.out/'regression_structure_band_summary.csv',index=False);cc=save(crows,'regression_structure_correlation_per_seed');cs=cc.groupby(['feature','target']).spearman.agg(['median','min','max']).reset_index();cs.to_csv(a.out/'regression_structure_correlation_summary.csv',index=False);print('STRUCTURE\n',sm.to_string(index=False));print('STRUCTURE CORRELATION\n',cs.to_string(index=False))
