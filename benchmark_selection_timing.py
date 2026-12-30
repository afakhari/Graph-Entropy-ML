"""Time actual model-free acquisition policies on original splits, no GCN fits."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from statistics import median, mean, stdev
from time import perf_counter, process_time
import random

from revision_report import read_records, write_csv
from run_timing_revision import windows_clocks, suspended

METHODS=("random","degree_matched","structural_entropy","community_coverage",
         "degree_coverage","structural_coverage","graph_entropy_variation",
         "ses_score_coverage","entropy_reduction_coverage","boundary_coverage",
         "h1_coverage","hybrid_coverage")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--original",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--repeats",type=int,default=3)
    a=p.parse_args()
    if a.repeats<1:
        p.error("Positive repeats required")
    import torch
    import hydra
    from omegaconf import OmegaConf
    import main as experiment_main  # registers original config/resolvers
    from graph_al.data.build import get_dataset
    from graph_al.model.build import get_model
    from graph_al.acquisition.build import get_acquisition_strategy
    from graph_al.utils.seed import phase_generator
    protocol=json.loads((a.original/"protocol.json").read_text(encoding="utf-8"))
    torch.set_num_threads(protocol["threads"])
    records={(r["dataset"],r["method"],r["seed"]):r for r in read_records(a.original)}
    rows=[]
    header=["dataset","method","seed","repeat","sequence_match","estimated_suspended_seconds",
            "cold_round","cold_wall_ms","warm_total_wall_ms","total_wall_ms",
            "cold_cpu_ms","warm_total_cpu_ms","total_cpu_ms","eligible"]
    def fingerprint(dataset,initial):
        return {**{name:hashlib.sha256(getattr(dataset.data,name).cpu().numpy().tobytes()).hexdigest()
                   for name in ("mask_val","mask_test")}, "initial":sorted(initial)}
    with hydra.initialize_config_dir(config_dir=str(Path(__file__).resolve().parent/"config"),version_base=None):
        for ds in protocol["datasets"]:
            for seed in protocol["seeds"]:
                configs={}
                for method in METHODS:
                    cfg=hydra.compose(config_name="main",overrides=[
                        "model=gcn",f"data={ds}",f"acquisition_strategy={method}","data.root=./data",
                        "data.num_splits=1","model.num_inits=1","model.trainer.use_gpu=False",
                        "acquisition_strategy.num_steps=20",f"seed={seed}","matched_rng=True"])
                    OmegaConf.resolve(cfg)
                    configs[method]=hydra.utils.instantiate(cfg,_convert_="object")
                cfg=configs["random"]
                dataset=get_dataset(cfg.data,phase_generator(seed,"dataset"))
                dataset.split(generator=phase_generator(seed,"split",0))
                model=get_model(cfg.model,dataset,phase_generator(seed,"model",0,0,0)).eval()
                initial=records[ds,"random",seed]["audit"]["acquired"][0]
                if fingerprint(dataset,initial)!=records[ds,"random",seed]["audit"]["fingerprint"]:
                    raise RuntimeError(f"Original split mismatch: {ds}/{seed}")
                for rep in range(1,a.repeats+1):
                    order=list(METHODS)
                    random.Random(seed*100+rep).shuffle(order)
                    for method in order:
                        cfg=configs[method]
                        dataset.reset_train_idxs()
                        dataset.add_to_train_idxs(torch.tensor(initial))
                        strategy=get_acquisition_strategy(cfg.acquisition_strategy,model,dataset,
                                                          phase_generator(seed,"setup_benchmark"))
                        if strategy.requires_model_prediction:
                            raise RuntimeError(f"Not model-free: {method}")
                        strategy.reset()
                        wall,cpu,chosen=[],[],[]
                        cold_round=None
                        sleep_start=windows_clocks()
                        for step in range(1,protocol["budget"]+1):
                            # Measure the original acquire() call, excluding fitting and
                            # mask update. Phase RNG setup is included, as in main.py.
                            before=getattr(strategy,"_structural_cache",None)
                            t,p0=perf_counter(),process_time()
                            with torch.no_grad():
                                idx,_=strategy.acquire(model,dataset,1,cfg.model,
                                                       phase_generator(seed,"acquire",0,0,step))
                            cpu.append((process_time()-p0)*1000)
                            wall.append((perf_counter()-t)*1000)
                            if before is None and getattr(strategy,"_structural_cache",None) is not None:
                                cold_round=step
                            chosen.append(idx.tolist())
                            dataset.add_to_train_idxs(idx)
                        sleep=suspended(sleep_start,windows_clocks())
                        original=records[ds,method,seed]["audit"]
                        match=chosen==original["acquired"][1:]
                        # For non-caching methods there is no identifiable cache-build
                        # round; the first query is reported separately.
                        j=(cold_round or 1)-1
                        eligible=match and sleep is not None and sleep<=2
                        rows.append((ds,method,seed,rep,match,sleep,cold_round or "",
                                     wall[j],sum(wall)-wall[j],sum(wall),cpu[j],
                                     sum(cpu)-cpu[j],sum(cpu),eligible))
                    write_csv(a.out/"selection_timing_per_repeat.csv",header,rows)
                    print(f"Selection benchmark {ds} seed={seed} repeat={rep}/{a.repeats}",flush=True)
    # Aggregate across seeds, not treating repeated measurements as independent seeds.
    summary=[]
    for ds in protocol["datasets"]:
        for method in METHODS:
            groups=[]
            for seed in protocol["seeds"]:
                selected=[r for r in rows if r[:3]==(ds,method,seed) and r[-1]]
                if selected:
                    groups.append([median(r[i] for r in selected) for i in (7,8,9,10,11,12)])
            if groups:
                values=[]
                for col in zip(*groups):
                    values.extend([mean(col),stdev(col) if len(col)>1 else "",median(col)])
            else:
                values=[""]*18
            summary.append((ds,method,len(groups),sum(r[-1] for r in rows if r[:2]==(ds,method)),*values))
    cols=("cold_or_first_wall","remaining_wall","total_wall","cold_or_first_cpu","remaining_cpu","total_cpu")
    write_csv(a.out/"selection_timing_summary.csv",["dataset","method","n_seeds","eligible_repeats",
              *[f"{k}_{s}_ms" for k in cols for s in ("mean","sd","median")]],summary)
    print("Selection timing benchmark complete.",flush=True)


if __name__=="__main__":
    main()
