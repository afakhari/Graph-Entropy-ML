# English LaTeX article preparation
The manuscript has not been written yet. `main.tex` is a section skeleton; `preview.tex` is a separate layout proof using actual results. `metadata.tex` contains the official title and unfilled author/course fields. `WRITING_PLAN.md` and `SOURCE_LEDGER.md` define the scope, references and evidence mapping. No university template was supplied; the chosen design is an A4 single-column course research article, not an official JMLR/IEEE submission template.

## Build locally
From this directory, Python 3.10+ standard library only for generating assets. Install TeX Live or MiKTeX with LuaLaTeX, latexmk, Biber, Libertinus, PGFPlots, and standard packages if not already available.

    python prepare_assets.py
    latexmk -lualatex -interaction=nonstopmode -halt-on-error preview.tex

The preview was compiled with TeX Live 2025/dev and Biber 2.20. No network, model training, shell escape or CI required. To begin writing, replace `sections/outline.tex` with full sections; compile `main.tex` using the same command. Do not submit the preview or skeleton.

## Overleaf (optional)
Upload the standalone article preparation ZIP, select LuaLaTeX as compiler and preview.tex as main document to inspect the design. Select main.tex when drafting. Generated TeX plots/tables are included in the ZIP; no Python execution in Overleaf required. This is not a tested Overleaf session; local compilation was tested. Do not purchase integration solely for this purpose. Git remains authoritative for manuscript and evidence.

## Data and assets
`data/` contains exact copies of selected archived CSVs, with SHA256 in generated/asset_manifest.json. `prepare_assets.py` recomputes 6 tables and 5 PGFPlots figures. It uses no random data and no manual numeric re-entry; full tables in repository research_evidence/full_tables remain authoritative. Corpus, raw model weights, seed traces and audits remain in research_evidence/raw and full_tables; they need not be uploaded to Overleaf. Curves use the four common methods for readability; all methods in tables. The article must cover the other historical analyses (E06, E10, E20, etc.) from the evidence register/appendix, not treat this proof as the complete manuscript.
