"""Strict five-seed reports for the instructor revision; percentages in CSV."""
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import mean, stdev

METRICS = ("macro_f1/test", "accuracy/test")
BASELINES = ("community_coverage", "degree_coverage", "structural_entropy", "random")


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def atomic_json(path, value):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False), encoding="utf-8")
    tmp.replace(path)


def aulc(values):
    if len(values) < 2:
        raise ValueError("AULC requires at least one acquisition")
    return sum((a+b)/2 for a, b in zip(values, values[1:]))/(len(values)-1)


def audit(dest, budget, epochs):
    import torch
    metrics_files = list(dest.rglob("acquisition_curve_metrics.pt"))
    masks_files = list(dest.rglob("masks-*.ckpt"))
    if len(metrics_files) != 1 or len(masks_files) != 1:
        raise ValueError(f"Expected exactly one metrics and masks file: {dest}")
    # Only load locally generated, trusted PyTorch outputs.
    data = torch.load(metrics_files[0], map_location="cpu", weights_only=False)
    masks = torch.load(masks_files[0], map_location="cpu", weights_only=False)

    def series(key):
        runs = data[key]
        if len(runs) != 1 or len(runs[0]) != budget+1:
            raise ValueError(f"Incomplete or duplicated {key}: {dest}")
        return runs[0]

    curves = {}
    for key in METRICS:
        values = [float(v) for v in series(key)]
        if any(not math.isfinite(v) or not 0 <= v <= 1 for v in values):
            raise ValueError(f"Invalid {key}: {dest}")
        curves[key] = values
    if [int(v) for v in series("acquisition_step")] != list(range(budget+1)):
        raise ValueError("Invalid acquisition steps")
    acquisitions = [torch.as_tensor(v).flatten().long().tolist() for v in series("acquired_idxs")]
    initial = acquisitions[0]
    if not initial or any(len(v) != 1 for v in acquisitions[1:]):
        raise ValueError("Invalid initial labels or acquisition size")
    all_ids = [v for step in acquisitions for v in step]
    keys = ("mask_train", "mask_val", "mask_test", "mask_train_pool")
    m = {key: torch.as_tensor(masks[key]).bool().flatten() for key in keys}
    n = len(m["mask_train"])
    if any(len(x) != n for x in m.values()) or any(v < 0 or v >= n for v in all_ids):
        raise ValueError("Invalid node indices or mask dimensions")
    if len(set(all_ids)) != len(all_ids):
        raise ValueError("Repeated acquisition")
    if any(bool((m[a] & m[b]).any()) for i,a in enumerate(keys) for b in keys[i+1:]):
        raise ValueError("Overlapping train/val/test/pool")
    if set(torch.where(m["mask_train"])[0].tolist()) != set(all_ids):
        raise ValueError("Final training mask differs from acquired labels")
    actual = [int(x) for x in series("training_epochs")]
    best = [int(x) for x in series("best_epoch")]
    if any(not 1 <= b <= a <= epochs for a,b in zip(actual,best)):
        raise ValueError("Invalid best or actual epoch")
    train_time = [float(x) for x in series("training_seconds")]
    acquire_time = [0.0 if x is None else float(x) for x in series("acquisition_seconds")]
    if any(not math.isfinite(x) or x < 0 for x in train_time+acquire_time):
        raise ValueError("Invalid timings")
    for key in ("epoch_history/loss/train", "epoch_history/loss/val"):
        for history, count in zip(series(key), actual):
            if len(history) != count or not torch.isfinite(torch.as_tensor(history)).all():
                raise ValueError(f"Invalid history {key}")
    fingerprint = {key: hashlib.sha256(m[key].numpy().tobytes()).hexdigest()
                   for key in ("mask_val", "mask_test")}
    fingerprint["initial"] = sorted(initial)
    diagnostic_files = list(dest.rglob('node_diagnostics.csv'))
    if len(diagnostic_files)>1:
        raise ValueError('Duplicate node diagnostic files')
    diagnostic = ({'path':diagnostic_files[0].relative_to(dest).as_posix(), 'sha256':sha256(diagnostic_files[0])}
                  if diagnostic_files else None)
    return {
        'node_diagnostics': diagnostic,
        "metrics_path": metrics_files[0].relative_to(dest).as_posix(),
        "metrics_sha256": sha256(metrics_files[0]),
        "masks_path": masks_files[0].relative_to(dest).as_posix(),
        "masks_sha256": sha256(masks_files[0]),
        "fingerprint": fingerprint, "curves": curves, "acquired": acquisitions,
        "training_epochs": actual, "best_epochs": best,
        "training_seconds": train_time, "acquisition_seconds": acquire_time,
    }


def check_pairs(records):
    fingerprints = {}
    for r in records:
        key = (r["dataset"], r["seed"])
        if key in fingerprints and fingerprints[key] != r["audit"]["fingerprint"]:
            raise ValueError(f"Unmatched split or initial labels: {key}")
        fingerprints[key] = r["audit"]["fingerprint"]


def read_records(root):
    records = []
    for p in sorted(root.glob("*/*/seed_*/completed.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        a = r["audit"]
        for key in ("metrics", "masks"):
            path = p.parent / a[key+"_path"]
            if not path.is_file() or sha256(path) != a[key+"_sha256"]:
                raise ValueError(f"Invalid completion record: {p}")
        diagnostic = a.get('node_diagnostics')
        if diagnostic and sha256(p.parent/diagnostic['path'])!=diagnostic['sha256']:
            raise ValueError(f'Invalid node diagnostics: {p}')
        if (r["dataset"], r["method"], f"seed_{r['seed']}") != tuple(p.relative_to(root).parts[:3]):
            raise ValueError(f"Misplaced completion record: {p}")
        records.append(r)
    check_pairs(records)
    return records


def write_csv(path, header, rows):
    tmp = path.with_suffix(path.suffix+".tmp")
    with tmp.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    tmp.replace(path)


def stats(values):
    return mean(values), stdev(values) if len(values)>1 else ""


def report(root, records, expected_seeds):
    from collections import defaultdict
    check_pairs(records)
    grouped, steps, per_seed, timings = defaultdict(list), defaultdict(list), [], []
    paired = defaultdict(list)
    by_key = {}
    for r in records:
        ds, method, seed = r["dataset"], r["method"], r["seed"]
        a = r["audit"]
        for metric, curve in a["curves"].items():
            final, area = 100*curve[-1], 100*aulc(curve)
            per_seed.append((ds, method, seed, metric, final, area))
            grouped[ds, method, metric].append((seed, final, area))
            by_key[ds, method, seed, metric] = (final, area)
            for i, v in enumerate(curve):
                steps[ds, method, metric, i].append((seed, 100*v))
        timings.append((ds, method, seed, sum(a["training_seconds"]), sum(a["acquisition_seconds"]),
                        sum(a["training_epochs"]), mean(a["best_epochs"]), r["elapsed_seconds"]))
    expected = set(expected_seeds)
    summary = []
    for (ds, method, metric), rows in sorted(grouped.items()):
        seeds = [r[0] for r in rows]
        if len(set(seeds)) != len(seeds) or not set(seeds) <= expected:
            raise ValueError("Unexpected or duplicate seeds")
        fm, fs = stats([r[1] for r in rows])
        am, ass = stats([r[2] for r in rows])
        summary.append((ds,method,metric,len(rows),len(expected),set(seeds)==expected,fm,fs,am,ass))
    for (ds, method, seed, metric), (f, a) in sorted(by_key.items()):
        if method != "structural_coverage":
            continue
        for baseline in BASELINES:
            other = by_key.get((ds,baseline,seed,metric))
            if other is not None:
                paired[ds,baseline,metric].append((seed, f-other[0], a-other[1]))
    write_csv(root/"per_seed.csv", ["dataset","method","seed","metric","final_pct","aulc_pct"], per_seed)
    write_csv(root/"summary.csv", ["dataset","method","metric","n","expected_n","complete","final_mean_pct","final_sd_pct","aulc_mean_pct","aulc_sd_pct"], summary)
    write_csv(root/"learning_curves.csv", ["dataset","method","metric","step","n","mean_pct","sd_pct"],
              [(ds,m,k,i,len(v),*stats([x[1] for x in v])) for (ds,m,k,i),v in sorted(steps.items())])
    write_csv(root/"ablation_per_seed.csv", ["dataset","baseline","metric","seed","final_delta_pp","aulc_delta_pp"],
              [(ds,b,k,*row) for (ds,b,k),v in sorted(paired.items()) for row in v])
    write_csv(root/"ablation_summary.csv", ["dataset","baseline","metric","n","complete","final_delta_mean_pp","final_delta_sd_pp","aulc_delta_mean_pp","aulc_delta_sd_pp"],
              [(ds,b,k,len(v),{r[0] for r in v}==expected,*stats([r[1] for r in v]),*stats([r[2] for r in v])) for (ds,b,k),v in sorted(paired.items())])
    write_csv(root/"timings.csv", ["dataset","method","seed","training_seconds","acquisition_seconds_including_first_preprocessing","total_epochs","mean_best_epoch","wall_seconds"], timings)


def plots(root, records):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from collections import defaultdict
    groups = defaultdict(list)
    for r in records:
        groups[r["dataset"],r["method"]].append(r["audit"]["curves"]["macro_f1/test"])
    for dataset in sorted({k[0] for k in groups}):
        fig, ax = plt.subplots(figsize=(10,6))
        for (ds, method), curves in sorted(groups.items()):
            if ds != dataset:
                continue
            values = [stats([100*c[i] for c in curves]) for i in range(len(curves[0]))]
            y = [v[0] for v in values]
            sd = [v[1] if v[1] != "" else 0 for v in values]
            x = list(range(len(y)))
            ax.plot(x,y,label=f"{method} (n={len(curves)})")
            ax.fill_between(x,[a-b for a,b in zip(y,sd)],[a+b for a,b in zip(y,sd)],alpha=.10)
        ax.set(xlabel="Additional queried labels",ylabel="Macro-F1 (%)",title=dataset)
        ax.legend(fontsize=7,ncol=2)
        ax.grid(alpha=.2)
        fig.tight_layout()
        fig.savefig(root/f"{dataset}_macro_f1.png",dpi=180)
        plt.close(fig)


def topology_report(root, records):
    """Report rank correlations and actual selected-node profiles, no label access."""
    from scipy.stats import spearmanr
    tables = {}
    correlations = []
    for r in records:
        a = r["audit"]
        d = a.get("node_diagnostics")
        if not d:
            continue
        key = (r["dataset"],r["seed"])
        path = root/r["dataset"]/r["method"]/f"seed_{r['seed']}"/d["path"]
        with path.open(newline="",encoding="utf-8") as f:
            table={int(x["node"]):x for x in csv.DictReader(f)}
        tables[key]=table
        if key[0] not in {x[0] for x in correlations}:
            for score in ("structural","ses","reduction","h1","boundary"):
                rho=float(spearmanr([float(x["degree"]) for x in table.values()],
                                    [float(x[score]) for x in table.values()]).statistic)
                correlations.append((key[0],len(table),score,rho if math.isfinite(rho) else ""))
    write_csv(root/"topology_correlations.csv",["dataset","nodes","score","spearman_with_degree"],correlations)
    profiles=[]
    for r in records:
        t=tables.get((r["dataset"],r["seed"]))
        if t is None:
            continue
        ids=[v for step in r["audit"]["acquired"][1:] for v in step]
        if not ids:
            continue
        nodes=[t[v] for v in ids]
        profiles.append((r["dataset"],r["method"],r["seed"],len(ids),
                         len({x["community"] for x in nodes}),
                         mean(float(x["degree"]) for x in nodes),
                         mean(float(x["boundary"]) for x in nodes),
                         mean(float(x["structural"]) for x in nodes)))
    write_csv(root/"selected_node_profiles.csv",["dataset","method","seed","queries","communities_touched","mean_degree",
              "mean_external_degree","mean_structural_score"],profiles)
