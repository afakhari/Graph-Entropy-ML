"""Five paired graph-regression seeds using the archived corpus; CPU only."""
import argparse
import csv
from datetime import datetime
import json
import os
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
from revision_report import sha256, atomic_json, write_csv


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,default=Path("research_evidence/raw/property_results_10000.zip"))
    p.add_argument("--out",type=Path,default=Path("results_gnn_revision"))
    p.add_argument("--seeds",type=int,nargs="+",default=[42,43,44,45,46])
    p.add_argument("--epochs",type=int,default=200)
    p.add_argument("--limit",type=int,default=600)
    p.add_argument("--dry-run",action="store_true")
    a=p.parse_args()
    if a.epochs<1 or a.limit<60 or not a.seeds or min(a.seeds)<0 or len(set(a.seeds))!=len(a.seeds):
        p.error("Invalid seeds, limit or epochs")
    os.chdir(Path(__file__).resolve().parent)
    a.input,a.out=a.input.resolve(),a.out.resolve()
    env=dict(os.environ,CUDA_VISIBLE_DEVICES="-1",OMP_NUM_THREADS="2",MKL_NUM_THREADS="2",PYTHONHASHSEED="0",PYTHONUNBUFFERED="1")
    if not a.dry_run:
        if subprocess.check_output(["git","status","--porcelain","--untracked-files=no"],text=True).strip():
            raise SystemExit("Tracked files modified")
        import importlib.metadata as md
        protocol=dict(commit=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
                      input_sha256=sha256(a.input),seeds=a.seeds,epochs=a.epochs,limit=a.limit,python=sys.version,
                      versions={k:md.version(k) for k in ("torch","torch-geometric","networkx","numpy","scikit-learn")})
        a.out.mkdir(parents=True,exist_ok=True)
        manifest=a.out/"protocol.json"
        if manifest.exists():
            if json.loads(manifest.read_text(encoding="utf-8"))!=protocol:
                raise SystemExit("Protocol changed; choose a fresh --out")
        else:
            if any(a.out.iterdir()):
                raise SystemExit("Nonempty unverified output")
            atomic_json(manifest,protocol)
    results=[]
    for seed in a.seeds:
        for mode in ("plain","entropy"):
            dest=a.out/f"seed_{seed}"/mode
            cmd=[sys.executable,"-m","graph_properties.gnn_demo","--input",str(a.input),"--out",str(dest),
                 "--limit",str(a.limit),"--epochs",str(a.epochs),"--seed",str(seed)]
            if mode=="entropy":
                cmd+=["--entropy-reference",str(dest.parent/"plain")]
            print(subprocess.list2cmdline(cmd),flush=True)
            if a.dry_run:
                continue
            marker=dest/"completed.json"
            if marker.exists():
                old=json.loads(marker.read_text(encoding="utf-8"))
                if old["command"]!=cmd or any(sha256(dest/k)!=v for k,v in old["hashes"].items()):
                    raise SystemExit(f"Invalid completion record: {dest}")
            else:
                if dest.exists():
                    saved=a.out/"_interrupted"/f"seed_{seed}_{mode}_{datetime.now().strftime('%Y%m%d-%H%M%S-%f')}"
                    saved.parent.mkdir(parents=True,exist_ok=True)
                    shutil.move(str(dest),str(saved))
                dest.parent.mkdir(parents=True,exist_ok=True)
                with (dest.parent/f"{mode}.log").open("a",encoding="utf-8") as log:
                    subprocess.run(cmd,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
                settings=json.loads((dest/"settings.json").read_text(encoding="utf-8"))
                if settings["status"]!="complete" or settings["seed"]!=seed or settings["epochs"]!=a.epochs:
                    raise SystemExit(f"Invalid settings: {dest}")
                atomic_json(marker,dict(command=cmd,hashes={k:sha256(dest/k) for k in
                    ("settings.json","splits.json","metrics.csv","predictions.csv","epoch_history.csv","model.pt")}))
            if mode=="entropy" and (dest/"splits.json").read_bytes()!=(dest.parent/"plain"/"splits.json").read_bytes():
                raise SystemExit("Paired regression split mismatch")
            with (dest/"metrics.csv").open(newline="",encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    if mode=="entropy" and r["model"]=="rf_multioutput":
                        continue
                    results.append((seed,r["model"],r["target"],float(r["mae"]),float(r["r2"])))
            write_csv(a.out/"per_seed.csv",["seed","model","target","mae","r2"],results)
            summary=[]
            for model,target in sorted({(x[1],x[2]) for x in results}):
                rr=[r for r in results if r[1:3]==(model,target)]
                def ms(i):
                    v=[r[i] for r in rr]
                    return statistics.mean(v),statistics.stdev(v) if len(v)>1 else ""
                summary.append((model,target,len(rr),len(rr)==len(a.seeds),*ms(3),*ms(4)))
            write_csv(a.out/"summary.csv",["model","target","n","complete","mae_mean","mae_sd","r2_mean","r2_sd"],summary)
    print("Graph regression plan complete",flush=True)


if __name__=="__main__":
    main()
