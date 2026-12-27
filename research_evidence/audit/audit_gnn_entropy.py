"""Audit the matched plain/entropy GCN experiments from their original ZIPs.
Independent CPU dense GCN forward, no PyG dependency and no retraining.
Run from directory containing the three input archives.
"""
import csv, hashlib, io, json, math, zipfile
from pathlib import Path
import networkx as nx
import numpy as np
import torch
import torch.nn.functional as F
from sklearn.metrics import mean_absolute_error, r2_score

ROOT = Path(__file__).resolve().parent

def digest(b):
    return hashlib.sha256(b).hexdigest()

def read_zip(name):
    p = ROOT / name
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        result = {Path(n).name:z.read(n) for n in z.namelist() if not n.endswith('/')}
    print(name, digest(p.read_bytes()), flush=True)
    return result

def records(b):
    return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))

plain = read_zip('results_gnn_demo_600.zip')
extra = read_zip('results_gnn_entropy_600.zip')
corpus = read_zip('property_results_10000.zip')
s0, s1 = [json.loads(d['settings.json']) for d in (plain, extra)]
for s in (s0,s1):
    assert s['status']=='complete'
    assert s['input_sha256']==digest(corpus['graphs.csv'])
for k in ('seed','limit','epochs','networkx','sklearn','numpy','torch','pyg','hidden','layers','batch_size','lr','node_inputs','target_mean','target_std'):
    assert s0[k]==s1[k], k
assert s1['reference_settings_sha256']==digest(plain['settings.json'])
assert s1['reference_splits_sha256']==digest(plain['splits.json'])
assert s1['graph_features']==['h1/log2(n)','h2/log2(n)','(h1-h2)/h1']
splits=json.loads(extra['splits.json'])
assert splits==json.loads(plain['splits.json'])
assert [len(splits[k]) for k in ('train','val','test')]==[384,96,120]
ids=sum(splits.values(),[])
assert len(ids)==len(set(ids))==600 and set(ids)==set(range(600))
rows={int(r['id']):r for r in records(corpus['graphs.csv'])[:600]}
graphs={i:nx.from_graph6_bytes(r['graph6'].encode('ascii')) for i,r in rows.items()}
groups={k:{nx.weisfeiler_lehman_graph_hash(graphs[i]) for i in v} for k,v in splits.items()}
assert not (groups['train']&groups['val'] or groups['train']&groups['test'] or groups['val']&groups['test'])
targets=['diameter','spectral_radius']
ytrain=np.array([[float(rows[i][k]) for k in targets] for i in splits['train']])
for vals, saved in [(ytrain.mean(0),s1['target_mean']),(ytrain.std(0),s1['target_std'])]:
    assert np.allclose(vals,saved,rtol=0,atol=1e-12)
def features(r):
    h1,h2,n=map(float,(r['h1'],r['h2'],r['n']))
    return [h1/math.log2(n) if n>1 else 0,h2/math.log2(n) if n>1 else 0,(h1-h2)/h1 if h1 else 0]
z=np.array([features(rows[i]) for i in splits['train']])
assert np.allclose(z.mean(0),s1['graph_feature_mean'],rtol=0,atol=1e-12)
assert np.allclose(z.std(0),s1['graph_feature_std'],rtol=0,atol=1e-12)
print('Matched input, config, splits, train scaling PASS',flush=True)
pred=[]
metric_residual=[]
checkpoint_errors=[]
torch.set_num_threads(2)
for d,s,kind in [(plain,s0,'echo_gcn'),(extra,s1,'echo_gcn_entropy')]:
    p=records(d['predictions.csv'])
    assert [int(r['id']) for r in p]==splits['test']
    a=np.array([[float(r[k]) for k in targets]+[float(r['gnn_'+k]) for k in targets]+[float(r['rf_'+k]) for k in targets] for r in p])
    assert np.isfinite(a).all()
    assert np.array_equal(a[:,:2],np.array([[float(rows[i][k]) for k in targets] for i in splits['test']]))
    pred.append(a)
    for r in records(d['metrics.csv']):
        j=targets.index(r['target']); col=j+(4 if r['model']=='rf_multioutput' else 2)
        assert [int(r[k]) for k in ('train','val','test')]==[384,96,120]
        for f,func in [('mae',mean_absolute_error),('r2',r2_score)]:
            v=func(a[:,j],a[:,col]); diff=abs(v-float(r[f])); metric_residual.append(diff); assert diff<1e-10
    state=torch.load(io.BytesIO(d['model.pt']),map_location='cpu',weights_only=True)
    assert all(torch.isfinite(v).all() for v in state.values())
    print(kind,'parameters',sum(v.numel() for v in state.values()),flush=True)
    with torch.no_grad():
        estimates=[]
        for i in splits['test']:
            g=graphs[i]; n=len(g)
            adj=torch.tensor(nx.to_numpy_array(g,nodelist=list(range(n))),dtype=torch.float32)+torch.eye(n)
            inv=adj.sum(1).rsqrt(); norm=inv[:,None]*adj*inv[None,:]
            x=torch.tensor([[1.,g.degree(v)/100.] for v in range(n)],dtype=torch.float32)
            h=F.linear(x,state['encoder.weight'],state['encoder.bias'])
            for k in range(3):
                h=norm@F.linear(h,state[f'convs.{k}.lin.weight'])+state[f'convs.{k}.bias']
            h=torch.cat([h.sum(0),h.max(0).values,h.mean(0)])
            if kind.endswith('entropy'):
                zz=(np.array(features(rows[i]))-s['graph_feature_mean'])/s['graph_feature_std']
                h=torch.cat([h,torch.tensor(zz,dtype=torch.float32)])
            h=F.leaky_relu(F.linear(h,state['readout.0.weight'],state['readout.0.bias']))
            h=F.linear(h,state['readout.2.weight'],state['readout.2.bias'])
            estimates.append(h.numpy())
        err=np.max(np.abs(np.array(estimates)*s['target_std']+s['target_mean']-a[:,2:4]),axis=0)
        assert np.max(err)<1e-4,err
        checkpoint_errors.append(err.tolist()); print('max checkpoint residual',err,flush=True)
assert np.allclose(pred[0][:,4:],pred[1][:,4:],rtol=0,atol=1e-10)
print('RF max difference',np.max(np.abs(pred[0][:,4:]-pred[1][:,4:])), 'metric max residual',max(metric_residual),flush=True)
result=[]
for fam in ['all','er','ba','ws','sbm','tree','geometric']:
    ix=[j for j,i in enumerate(splits['test']) if fam=='all' or rows[i]['family']==fam]
    for j,k in enumerate(targets):
        y=pred[0][ix,j]
        v0=mean_absolute_error(y,pred[0][ix,j+2]);v1=mean_absolute_error(y,pred[1][ix,j+2]);rf=mean_absolute_error(y,pred[0][ix,j+4])
        result.append(dict(family=fam,target=k,count=len(ix),plain_mae=v0,entropy_mae=v1,rf_mae=rf,relative_mae_reduction_pct=100*(v0-v1)/v0,plain_r2=r2_score(y,pred[0][ix,j+2]),entropy_r2=r2_score(y,pred[1][ix,j+2]),rf_r2=r2_score(y,pred[0][ix,j+4])))
with (ROOT/'gnn_entropy_comparison.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(result[0]));w.writeheader();w.writerows(result)
for r in result: print(r,flush=True)
print('validation MSE reduction %',100*(s0['best_val_mse']-s1['best_val_mse'])/s0['best_val_mse'])
print('comparison CSV SHA256',digest((ROOT/'gnn_entropy_comparison.csv').read_bytes()))
