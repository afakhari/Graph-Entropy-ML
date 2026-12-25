"""Export locally generated, trusted experiment outputs only."""
import argparse
import csv
from pathlib import Path
import torch
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def scalar(x):
    if isinstance(x, torch.Tensor) and x.numel() == 1:
        return x.item()
    return x if isinstance(x, (int, float)) else None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    root = parser.parse_args().root
    rows = []
    for path in sorted(root.rglob("acquisition_curve_metrics.pt")):
        data = torch.load(path, map_location="cpu", weights_only=False)
        for metric, runs in data.items():
            if not isinstance(runs, (list, tuple)):
                continue
            for run, steps in enumerate(runs):
                if not isinstance(steps, (list, tuple)):
                    continue
                for step, value in enumerate(steps):
                    value = scalar(value)
                    if value is not None:
                        rows.append((str(path.parent.relative_to(root)), str(metric), run, step, value))
    if not rows:
        raise SystemExit("No scalar experiment results found.")
    with (root / "metrics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["experiment", "metric", "run", "step", "value"])
        writer.writerows(rows)
    metrics = sorted({r[1] for r in rows if "accuracy" in r[1].lower()})
    for i, metric in enumerate(metrics):
        fig, ax = plt.subplots()
        for exp, run in sorted({(r[0], r[2]) for r in rows if r[1] == metric}):
            points = sorted((r[3], r[4]) for r in rows if r[:3] == (exp, metric, run))
            ax.plot(*zip(*points), marker="o", label=f"{exp.split('/')[0]} / {run}")
        ax.set(xlabel="Acquisition step", ylabel=metric)
        ax.legend(fontsize=7)
        fig.tight_layout()
        fig.savefig(root / f"accuracy_{i}.png", dpi=150)
        plt.close(fig)

if __name__ == "__main__":
    main()
