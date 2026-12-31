"""Regenerate the paired-acquisition forest plot from full-precision evidence."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path, help='Full-precision paired_contrasts.csv')
    parser.add_argument('--out', type=Path, default=Path(__file__).parent/'figures/paired_acquisition_effects.pdf')
    args = parser.parse_args()
    df = pd.read_csv(args.csv)
    sel = df[(df.metric == 'macro_f1/test') & (df.endpoint == 'aulc_pct')]
    keys = ['structural_coverage - community_coverage', 'structural_coverage - degree_coverage', 'structural_coverage - structural_entropy', 'structural_coverage - random', 'hybrid_coverage - random']
    labels = ['Structural coverage − community coverage', 'Structural coverage − degree coverage', 'Structural coverage − structural entropy', 'Structural coverage − random', 'Hybrid coverage − random']
    fig, ax = plt.subplots(figsize=(8.1, 3.75))
    yy = np.arange(len(keys))[::-1]
    for ds, lab, clr, off, mark in [('cora_ml', 'Cora-ML', '#176B73', .12, 'o'), ('citeseer', 'CiteSeer', '#48566A', -.12, 's')]:
        rows = sel[sel.dataset == ds].set_index('contrast').loc[keys]
        assert (rows.n == 5).all()
        m, lo, hi = [rows[col].to_numpy() for col in ('mean', 'ci95_low', 'ci95_high')]
        ax.errorbar(m, yy+off, xerr=[m-lo, hi-m], fmt=mark, markersize=4.7, capsize=3, linewidth=1.4, color=clr, label=lab)
    ax.axvline(0, color='#777777', lw=1, ls='--')
    ax.set_yticks(yy, labels, fontsize=9)
    ax.set_xlabel('Paired difference in normalized macro-F1 AULC (percentage points)', fontsize=9)
    ax.grid(axis='x', alpha=.18)
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.tick_params(axis='y', length=0)
    ax.legend(frameon=False, loc='lower right', ncol=2, fontsize=9)
    ax.set_ylim(-.65, len(keys)-.48)
    fig.tight_layout()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.out, bbox_inches='tight')
    plt.close(fig)


if __name__ == '__main__':
    main()
