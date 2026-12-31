# Main article and supplementary experimental results

The 29-page peer-review-style revision, **Structural Entropy for Active Node Selection: Disentangling Degree, Community Coverage, and Label Informativeness**, is the recommended submission. It retains the full theory, methodology, all current experimental results, RF corpus studies, classical comparisons, and independent label-placement and mathematical validation. A three-page companion supplement retains the superseded three-seed and 15-epoch GCN results and the detailed elapsed-time reconciliation. The earlier 31-page manuscript is preserved in commit `4d0ff53325a3d2b1a0e582ecd517edd521a538b0`.

- Main: `main.tex` (compiled PDF in the repository: `article.pdf`).
- Supplement: `supplementary.tex` / `supplementary.pdf`.
- `figures/`: vector PDF figures, including the new paired acquisition forest plot.
- `plot_paired_effects.py`: regenerate that plot from the full-precision `paired_contrasts.csv` in the revision evidence directory.

Build from this directory:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error supplementary.tex
```

On Overleaf, upload the source ZIP contents and choose pdfLaTeX; select `main.tex` or `supplementary.tex` as the main document. No training or bibliography build is necessary. The revised article and supplement were compiled and visually reviewed. All 27 original table data bodies were retained across the two documents; 240 current classification values were checked against the full-precision performance summaries. The additional plot and literature comparison do not introduce new model training or measured baselines. See `REVISION_REVIEW.md` for scope and remaining limitations.
