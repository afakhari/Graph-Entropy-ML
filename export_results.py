"""Summarize trusted local experiment results, including label entropy."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
import numpy as np
import torch
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def scalar(value):
    if isinstance(value, torch.Tensor) and value.numel() == 1:
        return value.item()
    return value if isinstance(value, (int, float)) else None


def write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    root = parser.parse_args().root
    rows, classes, acquisitions = [], [], []
    for path in sorted(root.rglob("acquisition_curve_metrics.pt")):
        data = torch.load(path, map_location="cpu", weights_only=False)
        relative = path.parent.relative_to(root)
        experiment = relative.as_posix()
        strategy = relative.parts[0]
        seed = next((p[5:] for p in relative.parts if p.startswith("seed_")), "unknown")
        for metric, runs in data.items():
            if not isinstance(runs, (list, tuple)):
                continue
            for run, steps in enumerate(runs):
                if not isinstance(steps, (list, tuple)):
                    continue
                for step, value in enumerate(steps):
                    number = scalar(value)
                    if number is not None and np.isfinite(number):
                        rows.append((experiment, strategy, seed, str(metric), run, step, number))
                    if str(metric) == "acquired_class_distribution" and isinstance(value, torch.Tensor):
                        for label, fraction in enumerate(value.flatten().tolist()):
                            classes.append((experiment, strategy, seed, run, step, label, fraction))
                    if str(metric) == "acquired_idxs" and isinstance(value, torch.Tensor):
                        for node in value.flatten().tolist():
                            acquisitions.append((experiment, strategy, seed, run, step, node))
    if not rows:
        raise SystemExit("No scalar experiment results found.")
    write_csv(root / "metrics.csv", ["experiment","strategy","seed","metric","run","step","value"], rows)
    write_csv(root / "class_distribution.csv", ["experiment","strategy","seed","run","step","class","fraction"], classes)
    write_csv(root / "acquired_nodes.csv", ["experiment","strategy","seed","run","step","node"], acquisitions)
    groups = defaultdict(list)
    curves = defaultdict(dict)
    for experiment, strategy, seed, metric, run, step, value in rows:
        groups[strategy, metric, step].append(value)
        curves[strategy, metric, experiment, run][step] = value
    summary = []
    for (strategy, metric, step), values in sorted(groups.items()):
        summary.append((strategy, metric, step, len(values), np.mean(values), np.std(values, ddof=1) if len(values)>1 else ""))
    write_csv(root / "summary_by_step.csv", ["strategy","metric","step","n","mean","std"], summary)
    endpoints = defaultdict(list)
    for (strategy, metric, experiment, run), points in curves.items():
        x = np.array(sorted(points))
        y = np.array([points[i] for i in x])
        if len(x)>1 and np.array_equal(x, np.arange(x[-1]+1)):
            endpoints[strategy, metric].append((y[-1], np.trapz(y, x)/(x[-1]-x[0])))
    write_csv(root / "summary_final_auc.csv", ["strategy","metric","n","final_mean","final_std","normalized_auc_mean","normalized_auc_std"],
        [(s,m,len(v),np.mean(np.array(v)[:,0]),np.std(np.array(v)[:,0],ddof=1) if len(v)>1 else "",np.mean(np.array(v)[:,1]),np.std(np.array(v)[:,1],ddof=1) if len(v)>1 else "") for (s,m),v in sorted(endpoints.items())])
    selected = ["accuracy/test", "accuracy/val", "f1/test", "macro_f1/test", "macro_f1/val", "loss/test", "ece/test", "acquired_class_distribution_entropy"]
    for metric in selected:
        fig, ax = plt.subplots(figsize=(8,5))
        for strategy in sorted({s for s,m,t in groups if m==metric}):
            x = sorted(t for s,m,t in groups if s==strategy and m==metric)
            y = np.array([np.mean(groups[strategy,metric,t]) for t in x])
            sd = np.array([np.std(groups[strategy,metric,t],ddof=1) if len(groups[strategy,metric,t])>1 else 0 for t in x])
            ax.plot(x,y,marker="o",label=strategy)
            ax.fill_between(x,y-sd,y+sd,alpha=.12)
        if not ax.lines:
            plt.close(fig)
            continue
        ax.set(xlabel="Acquisition step (0 = initial labels)", ylabel=metric)
        ax.legend(fontsize=8)
        ax.grid(alpha=.2)
        fig.tight_layout()
        fig.savefig(root / (metric.replace("/","_")+".png"),dpi=180)
        plt.close(fig)
    print("Export complete:", root)


if __name__ == "__main__":
    main()
