# Research article

## Primary submission: comprehensive integrated manuscript

- [**Read the complete article (PDF)**](comprehensive/article.pdf) — 31 pages, 25 scientific tables, 17 figures, 29 references.
- [Supplementary experimental results (PDF)](comprehensive/supplementary.pdf) — 3 pages, with [LaTeX source](comprehensive/supplementary.tex).
- [Revision and self-review report](comprehensive/REVISION_REVIEW.md).
- [LaTeX source](comprehensive/main.tex), [vector figures](comprehensive/figures/), [supporting post-hoc evidence](comprehensive/evidence/) and [build guide](comprehensive/README.md).
- [Artifact integrity manifest](comprehensive/manifest.json) and [review and preparation](preparation/REVIEW.md).

The full manuscript integrates the five-seed revision and extended analysis of seed sensitivity, paired effects, ranking stability, acquisition segments, label balance, error distributions, graph structure and selection-cost tradeoffs into the main scientific narrative. The final conclusion reports the central quantitative findings. It preserves the RF corpus results, classical algorithm comparisons, mathematical derivations, controlled label-placement study, and label-placement analyses in the main text. Earlier three-seed / 15-epoch results and timing reconciliation are retained in the separate supplement. The article was compiled with pdfLaTeX and visually reviewed; the final log has no unresolved citations/references or overfull-box warnings. No additional model training was performed.

To compile, change into `paper/comprehensive/` and run `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`. Compile the separate supplement with `latexmk -pdf -interaction=nonstopmode -halt-on-error supplementary.tex`. The required vector PDFs are committed. The primary article is not the earlier seven-page condensation.

## Preserved previous versions

- [Previous 29-page revised manuscript](https://github.com/afakhari/Graph-Entropy-ML/blob/8c6d6ca877fdcf2faabae38bc3916b403be17e29/paper/comprehensive/article.pdf).
- [Previous 31-page integrated manuscript](https://github.com/afakhari/Graph-Entropy-ML/blob/4d0ff53325a3d2b1a0e582ecd517edd521a538b0/paper/comprehensive/article.pdf).

- [Seven-page condensed article](submission.tex), retained for history only.
- [Extended prior manuscript](main.tex), [generated historical figures/tables](generated/), [source ledger](SOURCE_LEDGER.md), [appendix evidence](APPENDIX_EVIDENCE.md). The older full manuscript has historical and later supplemental results; it is not the current submission.
- [Current numerical evidence](../research_evidence/revision_2026_12_30/README.md).

The historical extended manuscript uses LuaLaTeX/Biber; the current comprehensive manuscript uses pdfLaTeX without Python or Biber at build time.
