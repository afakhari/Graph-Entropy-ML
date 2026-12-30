"""Local CPU matched benchmark. Resume only verified completed runs."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import hashlib

METHODS = ("random", "age", "predictive_entropy", "graph_entropy_variation",
           "structural_entropy", "community_coverage", "structural_coverage")

EXTRA_METHODS = ("degree", "feat_prop")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", choices=("cora_ml", "citeseer"), default="cora_ml")
    p.add_argument("--out", type=Path, default=None)
    p.add_argument("--seeds", nargs="+", type=int, default=[42,43,44])
    p.add_argument("--methods", nargs="+", choices=METHODS + EXTRA_METHODS, default=list(METHODS))
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    root = Path(__file__).resolve().parents[2]
    os.chdir(root)
    out = (a.out or Path("results_matched_local" if a.data == "cora_ml" else "results_matched_citeseer")).resolve()
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="-1", WANDB_MODE="disabled",
               MPLBACKEND="Agg", OMP_NUM_THREADS="2", MKL_NUM_THREADS="2")
    for seed in dict.fromkeys(a.seeds):
        for method in dict.fromkeys(a.methods):
            dest = out / method / f"seed_{seed}"
            cmd = [sys.executable, "main.py", "model=gcn", f"data={a.data}",
                   f"acquisition_strategy={method}", "data.root=./data",
                   "data.num_splits=1", "model.num_inits=1", "model.trainer.use_gpu=False",
                   "model.trainer.max_epochs=100", "acquisition_strategy.num_steps=20",
                   f"seed={seed}", "wandb.disable=True", "print_summary=True",
                   f"output_base_dir={json.dumps(dest.as_posix())}"]
            print(subprocess.list2cmdline(cmd), flush=True)
            if a.dry_run:
                continue
            marker = dest / "completed.json"
            if marker.exists():
                record = json.loads(marker.read_text())
                files = list(dest.rglob("acquisition_curve_metrics.pt"))
                if record.get("command") == cmd and len(files)==1 and record["sha256"] == hashlib.sha256(files[0].read_bytes()).hexdigest():
                    print("Verified completed output; skipping", flush=True)
                    continue
                raise SystemExit(f"Invalid completion record: {dest}")
            if dest.exists() and any(dest.iterdir()):
                raise SystemExit(f"Unverified partial output: {dest}. Move it outside output root before retrying.")
            dest.mkdir(parents=True, exist_ok=True)
            subprocess.run(cmd, env=env, check=True)
            files = list(dest.rglob("acquisition_curve_metrics.pt"))
            if len(files)!=1:
                raise SystemExit(f"Expected exactly one metrics file: {dest}")
            import torch
            metrics = torch.load(files[0], map_location="cpu", weights_only=False)
            for key in ("accuracy/test", "macro_f1/test"):
                runs = metrics[key]
                if len(runs)!=1 or len(runs[0])!=21:
                    raise SystemExit(f"Incomplete {key}: {dest}")
            marker.write_text(json.dumps({"command":cmd,"sha256":hashlib.sha256(files[0].read_bytes()).hexdigest()}, indent=2))
    if not a.dry_run:
        subprocess.run([sys.executable,"export_results.py",str(out)],env=env,check=True)

if __name__ == "__main__":
    main()
