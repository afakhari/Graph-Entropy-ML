"""Re-measure only the three interrupted runs and benchmark model-free acquisition.
Original results are read-only; new outputs are kept in a separate directory.
"""
import argparse
import ctypes
import importlib.metadata
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from contextlib import contextmanager
from datetime import datetime
from statistics import median

from revision_report import audit, aulc, atomic_json, read_records, write_csv

TARGETS = (
    ("citeseer", "community_coverage", 43),
    ("citeseer", "hybrid_coverage", 42),
    ("cora_ml", "degree_matched", 46),
)


def key(r):
    return r["dataset"], r["method"], r["seed"]


def now():
    return datetime.now().strftime("%Y%m%d-%H%M%S-%f")


def windows_clocks():
    """Return boot elapsed and awake elapsed seconds (Windows only)."""
    if os.name != "nt":
        return None
    k = ctypes.windll.kernel32
    k.GetTickCount64.restype = ctypes.c_ulonglong
    k.QueryUnbiasedInterruptTime.argtypes = [ctypes.POINTER(ctypes.c_ulonglong)]
    k.QueryUnbiasedInterruptTime.restype = ctypes.c_int
    awake = ctypes.c_ulonglong()
    if not k.QueryUnbiasedInterruptTime(ctypes.byref(awake)):
        raise OSError("QueryUnbiasedInterruptTime failed")
    return k.GetTickCount64()/1000, awake.value/10_000_000


def suspended(start, end):
    if start is None or end is None:
        return None
    return max(0., (end[0]-start[0])-(end[1]-start[1]))


@contextmanager
def keep_awake():
    if os.name != "nt":
        print("WARNING: automatic sleep prevention unavailable on this OS.", flush=True)
        yield
        return
    k = ctypes.windll.kernel32
    k.SetThreadExecutionState.argtypes = [ctypes.c_uint]
    k.SetThreadExecutionState.restype = ctypes.c_uint
    if not k.SetThreadExecutionState(0x80000001):
        raise OSError("Could not request Windows system-awake state")
    try:
        yield
    finally:
        k.SetThreadExecutionState(0x80000000)


def compare(old, new):
    a, b = old["audit"], new["audit"]
    delta = max(abs(x-y) for m in a["curves"]
                for x,y in zip(a["curves"][m], b["curves"][m], strict=True))
    split = a["fingerprint"] == b["fingerprint"]
    ids = a["acquired"] == b["acquired"]
    epochs = a["training_epochs"] == b["training_epochs"]
    best = a["best_epochs"] == b["best_epochs"]
    sleep = new["estimated_suspended_seconds"]
    verified = split and ids and epochs and best and delta <= 1e-8 and sleep is not None and sleep <= 2
    return dict(split_match=split, acquisition_match=ids, epoch_match=epochs,
                best_epoch_match=best, max_curve_delta=delta, timing_eligible=verified)


def env_for(protocol):
    n = str(protocol["threads"])
    return dict(os.environ, CUDA_VISIBLE_DEVICES="-1", WANDB_MODE="disabled",
                MPLBACKEND="Agg", OMP_NUM_THREADS=n, MKL_NUM_THREADS=n,
                OPENBLAS_NUM_THREADS=n, NUMEXPR_NUM_THREADS=n, PYTHONHASHSEED="0",
                HYDRA_FULL_ERROR="1", PYTHONUNBUFFERED="1")


def verify_environment(protocol):
    if sys.version != protocol["python"]:
        raise SystemExit("Python differs from original protocol.")
    for name, version in protocol["versions"].items():
        if importlib.metadata.version(name) != version:
            raise SystemExit(f"Package differs: {name} (expected {version})")
    if subprocess.check_output(["git","status","--porcelain","--untracked-files=no"],text=True).strip():
        raise SystemExit("Tracked working tree is not clean.")
    # Only added timing tools/documentation may differ. Original source is frozen.
    subprocess.run(["git","diff","--exit-code",protocol["git_commit"],"HEAD","--",
                    "main.py","graph_al","graph_properties","config","revision_report.py",
                    "run_revision.py"],check=True)


def report_timing(out, originals, reruns):
    from collections import defaultdict
    rows, groups = [], defaultdict(list)
    for k, old in sorted(originals.items()):
        rr = reruns.get(k)
        c = compare(old,rr) if rr else None
        if k not in TARGETS:
            status, selected = "original_screened_not_certified",old
        elif c and c["timing_eligible"]:
            status, selected = "verified_remeasurement",rr
        else:
            status, selected = "excluded_pending_valid_remeasurement",None
        def secs(r,kind):
            if r is None:
                return ""
            return r["elapsed_seconds"] if kind=="wall" else sum(r["audit"][kind+"_seconds"])
        vals = [secs(selected,t) for t in ("wall","training","acquisition")]
        rows.append((*k,status,old["elapsed_seconds"],secs(rr,"wall"),
                     "" if rr is None else rr["estimated_suspended_seconds"],
                     *vals,*(c.values() if c else [""]*6)))
        if selected:
            groups[k[:2]].append(vals)
    write_csv(out/"timing_comparison.csv",
              ["dataset","method","seed","timing_source","original_wall_seconds","rerun_wall_seconds",
               "rerun_estimated_suspended_seconds","selected_wall_seconds","selected_training_seconds",
               "selected_acquisition_seconds","split_match","acquisition_match","epoch_match","best_epoch_match",
               "max_curve_delta","timing_eligible"],rows)
    from statistics import mean, stdev
    summary=[]
    for k,values in sorted(groups.items()):
        stats=[]
        for col in zip(*values):
            stats.extend([mean(col),stdev(col) if len(col)>1 else "",median(col)])
        summary.append((*k,len(values),*stats))
    write_csv(out/"timing_summary_screened_plus_reruns.csv",
              ["dataset","method","n",*[f"{t}_{s}_seconds" for t in ("wall","training","acquisition")
                                      for s in ("mean","sd","median")]],summary)
    pairs=[]
    for k,rr in sorted(reruns.items()):
        old=originals[k]
        for m,curve in old["audit"]["curves"].items():
            new=rr["audit"]["curves"][m]
            pairs.append((*k,m,100*curve[-1],100*new[-1],100*aulc(curve),100*aulc(new)))
    write_csv(out/"performance_reproduction.csv",
              ["dataset","method","seed","metric","original_final_pct","rerun_final_pct",
               "original_aulc_pct","rerun_aulc_pct"],pairs)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--original",type=Path,default=Path("results_matched_revision"))
    p.add_argument("--out",type=Path,default=Path("results_matched_timing_revision"))
    p.add_argument("--repeats",type=int,default=3)
    p.add_argument("--skip-benchmark",action="store_true")
    p.add_argument("--benchmark-only",action="store_true")
    p.add_argument("--dry-run",action="store_true")
    a=p.parse_args()
    if a.repeats<1 or (a.skip_benchmark and a.benchmark_only):
        p.error("Invalid options")
    os.chdir(Path(__file__).resolve().parent)
    source,out=a.original.resolve(),a.out.resolve()
    if source==out or source in out.parents or out in source.parents:
        raise SystemExit("Original and timing output must be separate, non-nested directories.")
    protocol=json.loads((source/"protocol.json").read_text(encoding="utf-8"))
    if protocol["smoke"] or protocol["budget"]!=20 or protocol["epochs"]!=300:
        raise SystemExit("Expected the original full revision protocol")
    verify_environment(protocol)
    originals={key(r):r for r in read_records(source)}
    from run_revision import CORE, EXTRA
    expected={(d,m,s) for d in protocol["datasets"] for m in CORE+EXTRA for s in protocol["seeds"]}
    if set(originals)!=expected or len(expected)!=150:
        raise SystemExit("Expected all 150 verified original runs.")
    for k in TARGETS:
        r=originals[k]
        raw=audit(source/k[0]/k[1]/f"seed_{k[2]}",protocol["budget"],protocol["epochs"])
        if raw!=r["audit"]:
            raise SystemExit(f"Original audit mismatch: {k}")
    env=env_for(protocol)
    if a.dry_run:
        print("Three timing reruns:",TARGETS)
        print("Model-free benchmark:",not a.skip_benchmark,"repeats:",a.repeats)
        return
    out.mkdir(parents=True,exist_ok=True)
    manifest=out/"timing_protocol.json"
    spec={"original_protocol":protocol,"timing_code_commit":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
          "targets":[list(k) for k in TARGETS],"repeats":a.repeats}
    if manifest.exists():
        if json.loads(manifest.read_text(encoding="utf-8"))!=spec:
            raise SystemExit("Timing protocol changed; use a new --out.")
    else:
        if any(out.iterdir()):
            raise SystemExit("Nonempty unverified timing directory")
        atomic_json(manifest,spec)
    with keep_awake():
        reruns={}
        for i,k in enumerate(TARGETS,1):
            old=originals[k]
            ds,m,seed=k
            dest=out/ds/m/f"seed_{seed}"
            cmd=[sys.executable,*old["command"][1:-1],f"output_base_dir={json.dumps(dest.as_posix())}"]
            marker=dest/"completed.json"
            if marker.exists():
                r=json.loads(marker.read_text(encoding="utf-8"))
                if r["command"]!=cmd or audit(dest,20,300)!=r["audit"]:
                    raise SystemExit(f"Invalid rerun record {dest}")
                if compare(old,r)["timing_eligible"] or a.benchmark_only:
                    reruns[k]=r
                    print(f"[{i}/3] verified existing rerun {k}",flush=True)
                    continue
                print(f"[{i}/3] previous rerun not timing-eligible; preserving it",flush=True)
            if a.benchmark_only:
                continue
            if dest.exists():
                archive=out/"_attempts"/ds/m/f"seed_{seed}_{now()}"
                archive.parent.mkdir(parents=True,exist_ok=True)
                shutil.move(str(dest),str(archive))
            dest.mkdir(parents=True)
            print(f"[{i}/3] Measuring {ds} {m} seed={seed}",flush=True)
            with (dest/"run.log").open("w",encoding="utf-8") as log:
                start_clock=windows_clocks()
                start=time.perf_counter()
                subprocess.run(cmd,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
                elapsed=time.perf_counter()-start
                pause=suspended(start_clock,windows_clocks())
            r=dict(dataset=ds,method=m,seed=seed,command=cmd,elapsed_seconds=elapsed,
                   estimated_suspended_seconds=pause,audit=audit(dest,20,300))
            atomic_json(marker,r)
            reruns[k]=r
            report_timing(out,originals,reruns)
            print(f"  {elapsed:.1f}s; sleep estimate={pause}; {compare(old,r)}",flush=True)
        report_timing(out,originals,reruns)
        if not a.skip_benchmark:
            subprocess.run([sys.executable,"benchmark_selection_timing.py","--original",str(source),
                            "--out",str(out),"--repeats",str(a.repeats)],env=env,check=True)
    print(f"Timing reports saved in {out}. Original performance remains unchanged.",flush=True)


if __name__=="__main__":
    main()
