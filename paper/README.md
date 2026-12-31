# Research article

## Primary submission: comprehensive integrated manuscript

- [**Read the complete article (PDF)**](comprehensive/article.pdf) — 31 pages, 27 scientific tables, 14 figures, 29 references.
- [LaTeX source](comprehensive/main.tex), [vector figures](comprehensive/figures/), [supporting post-hoc evidence](comprehensive/evidence/) and [build guide](comprehensive/README.md).
- [Artifact integrity manifest](comprehensive/manifest.json) and [review and preparation](preparation/REVIEW.md).

The full manuscript integrates the five-seed revision and new analyses into the main scientific narrative. It preserves the RF corpus results, classical algorithm comparisons, mathematical derivations, controlled label-placement study, and earlier three-seed / 15-epoch results in explicitly historical appendices. The article was compiled with pdfLaTeX and visually reviewed; the final log has no unresolved citations/references or overfull-box warnings. No additional model training was performed.

To compile, change into `paper/comprehensive/` and run `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`. The required vector PDFs are committed. The primary article is not the earlier seven-page condensation.

## Preserved previous versions

- [Seven-page condensed article](submission.tex), retained for history only.
- [Extended prior manuscript](main.tex), [generated historical figures/tables](generated/), [source ledger](SOURCE_LEDGER.md), [appendix evidence](APPENDIX_EVIDENCE.md). The older full manuscript has historical and later supplemental results; it is not the current submission.
- [Current numerical evidence](../research_evidence/revision_2026_12_30/README.md).

The historical extended manuscript uses LuaLaTeX/Biber; the current comprehensive manuscript uses pdfLaTeX without Python or Biber at build time.
