"""Resumable CPU-only instructor revision, with verified incremental exports."""
import argparse
from datetime import datetime
import importlib.metadata
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from revision_report import audit, atomic_json, check_pairs, plots, read_records, report, topology_report

CORE = ("random","degree_matched","structural_entropy","community_coverage","degree_coverage","structural_coverage")
EXTRA = ("age","predictive_entropy","feat_prop","graph_entropy_variation","ses_score_coverage",
         "entropy_reduction_coverage","boundary_coverage","h1_coverage","hybrid_coverage")
DATASETS = ("cora_ml","citeseer")
SEEDS = (42,43,44,45,46)


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S-%f")


def version(name):
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return "missing"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--profile",choices=("core","all"),default="core")
    p.add_argument("--out",type=Path)
    p.add_argument("--seeds",type=int,nargs="+",default=list(SEEDS))
    p.add_argument("--epochs",type=int,default=300)
    p.add_argument("--budget",type=int,default=20)
    p.add_argument("--threads",type=int,default=2)
    p.add_argument("--smoke",action="store_true",help="Separate short integration run")
    p.add_argument("--dry-run",action="store_true")
    a = p.parse_args()
    if min(a.epochs,a.budget,a.threads) < 1 or len(set(a.seeds)) != len(a.seeds) or any(x<0 for x in a.seeds):
        p.error("Positive epochs/budget/threads and distinct nonnegative seeds required")
    if a.smoke:
        a.seeds, a.epochs, a.budget = [42], 3, 2
        stages = (("random","community_coverage","degree_coverage","structural_coverage"),)
        datasets = ("cora_ml",)
    else:
        stages = (CORE,EXTRA) if a.profile=="all" else (CORE,)
        datasets = DATASETS
    root = Path(__file__).resolve().parent
    os.chdir(root)
    out = (a.out or Path("results_matched_revision_smoke" if a.smoke else "results_matched_revision")).resolve()
    env = dict(os.environ,CUDA_VISIBLE_DEVICES="-1",WANDB_MODE="disabled",MPLBACKEND="Agg",
               OMP_NUM_THREADS=str(a.threads),MKL_NUM_THREADS=str(a.threads),
               OPENBLAS_NUM_THREADS=str(a.threads),NUMEXPR_NUM_THREADS=str(a.threads),
               PYTHONHASHSEED="0",HYDRA_FULL_ERROR="1",PYTHONUNBUFFERED="1")
    plan = [(ds,seed,method) for methods in stages for seed in a.seeds for ds in datasets for method in methods]
    print(f"Planned {len(plan)} runs; {len(plan)*(a.budget+1)} model fits; output={out}",flush=True)

    def command(ds,seed,method,dest):
        return [sys.executable,"main.py","model=gcn",f"data={ds}",f"acquisition_strategy={method}",
                "data.root=./data","data.num_splits=1","model.num_inits=1","model.trainer.use_gpu=False",
                f"model.trainer.max_epochs={a.epochs}",f"acquisition_strategy.num_steps={a.budget}",
                f"seed={seed}","matched_rng=True","wandb.disable=True","print_summary=False",
                "progress_bar=False",f"output_base_dir={json.dumps(dest.as_posix())}"]
    if a.dry_run:
        for ds,seed,method in plan:
            print(subprocess.list2cmdline(command(ds,seed,method,out/ds/method/f"seed_{seed}")))
        return

    # A new experiment must not silently mix incompatible checkpoints.
    revision = subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
    if subprocess.check_output(["git","status","--porcelain","--untracked-files=no"],text=True).strip():
        raise SystemExit("Tracked files are modified. Commit/stash deliberately before running.")
    protocol = dict(schema=1,git_commit=revision,seeds=a.seeds,datasets=list(datasets),
                    epochs=a.epochs,budget=a.budget,threads=a.threads,smoke=a.smoke,
                    python=sys.version,versions={k:version(k) for k in
                    ("torch","torch-geometric","networkx","numpy","scikit-learn","scikit-learn-extra","hydra-core")})
    out.mkdir(parents=True,exist_ok=True)
    manifest = out/"protocol.json"
    if manifest.exists():
        if json.loads(manifest.read_text(encoding="utf-8")) != protocol:
            raise SystemExit("Protocol differs; select a new --out (do not mix runs).")
    else:
        if any(out.iterdir()):
            raise SystemExit("Output already exists without a protocol; choose a fresh --out.")
        atomic_json(manifest,protocol)
    records = read_records(out)
    completed = {(r["dataset"],r["seed"],r["method"]):r for r in records}
    report(out,records,a.seeds)
    for i,(ds,seed,method) in enumerate(plan,1):
        dest = out/ds/method/f"seed_{seed}"
        cmd = command(ds,seed,method,dest)
        key = (ds,seed,method)
        if key in completed:
            if completed[key]["command"] != cmd:
                raise SystemExit(f"Command differs: {dest}; use same environment and output path.")
            print(f"[{i}/{len(plan)}] verified, skipping {ds} {method} {seed}",flush=True)
            continue
        if dest.exists():
            # Preserve interrupted or failed attempts outside the report's glob.
            saved = out/"_interrupted"/ds/method/f"seed_{seed}_{stamp()}"
            saved.parent.mkdir(parents=True,exist_ok=True)
            shutil.move(str(dest),str(saved))
            print(f"Preserved incomplete run: {saved}",flush=True)
        dest.mkdir(parents=True)
        print(f"[{i}/{len(plan)}] {ds} {method} seed={seed}; log={dest/'run.log'}",flush=True)
        started = time.perf_counter()
        with (dest/"run.log").open("w",encoding="utf-8") as log:
            log.write(subprocess.list2cmdline(cmd)+"\n")
            log.flush()
            subprocess.run(cmd,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
        result = dict(dataset=ds,seed=seed,method=method,command=cmd,
                      elapsed_seconds=time.perf_counter()-started,audit=audit(dest,a.budget,a.epochs))
        check_pairs(records+[result])
        atomic_json(dest/"completed.json",result)
        records.append(result)
        completed[key]=result
        report(out,records,a.seeds)
        topology_report(out,records)
        print(f"Completed {ds} {method} {seed} in {result['elapsed_seconds']:.1f}s",flush=True)
    topology_report(out,records)
    plots(out,records)
    print(f"Verified reports: {out/'summary.csv'} and {out/'ablation_summary.csv'}",flush=True)


if __name__=="__main__":
    main()
