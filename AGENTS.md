# Project continuity instructions

Read this file and graph_properties/REPRODUCTION_FIRST.md and graph_properties/RESEARCH_PROTOCOL.md before changing code. Inspect current branch, commits, CI and existing outputs; chat history is not authoritative.

## User goals (Persian)
- پیش‌بینی برخی خواص گراف با ماشین لرنینگ
- استفاده از آنتروپی گراف جهت انتخاب رأس‌های مناسب برای برچسب‌گذاری
University deliverable, defensible results, minimum effort and trial-and-error, maximum reuse of successful documented research. CPU Windows laptop; university compute is out of scope for now. Approximately 100k graphs is a target to clarify against instructor requirements; do not silently replace required generation with collection.

## Working rules
- Preserve main and existing results; work on research/graph-properties until reviewed.
- Search literature and existing code before implementing. Prefer ready datasets, published settings, existing AGE and UQ framework. Reuse licensed code with notices; no direct copying of unlicensed repositories.
- Published results, reproduced results and original experiments must be clearly separated. Never invent outcomes or suppress negative results. No test-label leakage or test-set tuning.
- Do not add architectures, broad hyperparameter searches, GPU requirements, UI or unrelated infrastructure without demonstrated need.
- Density is exact from n,m; do not present trivial leakage as ML success. Specify spectral target and disconnected graph handling.
- Before rerunning, inspect available outputs. Verify changes with minimal tests. Report blockers and actual execution status.
- At the end of each work session update PROJECT_STATE.md with verified commits, tests, outputs, decisions and next action. Never claim completion solely because code exists.

## Continuation
Read PROJECT_STATE.md, then verify its claims against current repository and CI. If stale, update it. Continue the highest-priority unresolved task, not a new parallel project.

## Local-first compute policy (user requirement)
Conserve GitHub Actions quota. All five research workflows are manual-only. Do not dispatch CI or rerun jobs without explicit user approval; prefer existing artifacts, local lightweight checks and Windows CPU execution by the user. Provide exact local commands and preserve results/resume where practical. Existing runs are not automatically cancelled by workflow edits. Keep main unchanged.

## Mandatory research documentation and presentation
Maintain graph_properties/RESEARCH_EVIDENCE_REGISTER.md after each research session. Record all experiments, literature investigated, negative results, rejected alternatives, provenance and decisions. Verify original bibliographic sources before submission. Final Persian report and presentation must include this evidence, with full tables and literature in appendices as needed. Preserve raw artifacts before expiry. No CI triggered intentionally for documentation.

## Current priority (user update)
Focus on scientific/technical foundations and licensed reuse of existing implementations and published experiments. Defer PowerPoint until explicitly requested. Preserve old results; distinguish exploratory diagnostics from confirmatory evaluation. Read graph_properties/FOUNDATION_PROTOCOL.md and latest E20/E21 state before new experiments.

## Grade-first scope (latest user direction, 2026-12-26)
The target is a solid university course submission with minimum time, computation and unnecessary novelty, not a publication or state-of-the-art method. Prefer existing licensed code, ready datasets, published benchmarks and already completed local experiments. Reuse published findings with source identification; never relabel them as local executions. Make an additional experiment only if it fills an actual assignment requirement or a material gap in the demonstration. The 39 existing matched GCN runs and 10k graph corpus are the default evidence base. Advanced optimization, extra seeds/datasets and extensive confirmatory experiments are optional rather than automatic gates. See the latest grade-first scope in COMPLETION_ROADMAP.md. No PowerPoint for now; no automatic CI.

## E31 — Official title and article-format report (2026-12-27)
User approved the exact Persian project title: تحلیل و ارزیابی نقش آنتروپی گراف در پیش‌بینی خواص ساختاری و انتخاب رأس‌های مناسب برای برچسب‌گذاری با استفاده از یادگیری ماشین و شبکه‌های عصبی گرافی
English rendering: Analysis and Evaluation of Graph Entropy in Structural Property Prediction and Active Node Selection Using Machine Learning and Graph Neural Networks.
User proposed an article-style LaTeX report. Plan: Persian XeLaTeX/XePersian, BibTeX references, abstract, introduction, theory, related work, methodology, experimental design, two results sections, discussion, conclusion and appendices. Base all local claims on verified E01–E30 evidence and Git archives; clearly identify published results, negative findings and limitations. No new experiments or CI by default; slides still deferred. Author/institution/template not specified, use placeholders if needed. No LaTeX manuscript or PDF generated in this decision step.


## E32 — English article pre-writing preparation (2026-12-27)
User explicitly selected English LaTeX; this supersedes the earlier Persian report/XeLaTeX plan in E31 and any older Persian-document instruction. Persian conversation may continue, but the article itself must be entirely English. A4 single-column, Libertinus, navy/teal, LuaLaTeX, BibLaTeX/Biber, Booktabs, PGFPlots; no required university template supplied. Official title unchanged. Do not start new experiments or CI. Manuscript prose not yet written.
- GitHub paper/ scaffold and eight byte-identical archived CSVs: 22c34218397f1360f5dd0b90c9bfda5587080341. Asset generator and 17-reference bibliography: a99c73c8c2f4bd7bc3635107911fbc7e98e4086a. Writing plan, source ledger and build README: 796d7fe525cf29c6db5880bb5cae2ce99ba7040f. Generated six tables, five vector figures and asset manifest: 3d628bbe2d883473121561e2aa1e5284f18ee65c. Supplemental appendix evidence: 4209502c76d9cb845dde644c2be1d436e39e1680.
- All source/derived assets and data were compared with local tested files using Git blob hashes. 20 RF fits, 14 GNN comparison rows, 39 matched active-learning runs (78 per-seed metric rows), 273 aggregated curve rows. Supplementary E06 aggregation rechecked from 450 archived rows; E10 family holdout recovered from original CSV. Cora percentages converted from fractions; CiteSeer per-seed table already percentages. No new training or altered results.
- preview.tex compiled locally with latexmk -lualatex, TeX Live 2025/dev and Biber 2.20; 6 A4 pages, 17 bibliography entries; inspected rendered pages and corrected plot clipping/overfull layout. Final local preview PDF 68753 bytes. Preview is a layout proof, not an article. main.tex is a section skeleton. Standalone Overleaf-ready ZIP with 33 files, CRC pass, SHA256 0a2df3775b4f8faa3b13a0a1b78b6b11e31358a13a5350ea3ea4ccd64432ab23, delivered separately; actual Overleaf compile not tested. No plugin/purchase needed. Source in GitHub is authoritative; PDF/ZIP not committed.
- Bibliography metadata checked using publisher/conference records, abstracts or accessible alternate indexes; not all full texts accessible. SOURCE_LEDGER.md records access limitations and exact allowable claims, with local vs external results explicitly separated. Additional historical references and rejected approaches must be covered in manuscript/appendix using the existing evidence register; do not imply all external full papers were read or all bibliographic details of optional references are final.
- Pending before final submission: author, institution, course, instructor, date and any mandatory template/length; placeholders until user provides them. 100k graphs remains conditional on instructor. Next write English manuscript following paper/WRITING_PLAN.md, APPENDIX_EVIDENCE.md, SOURCE_LEDGER.md and archive evidence, methods/results first, then discussion and introduction, abstract last. Compile and visually check final PDF. Slides remain deferred.

## E33 — Author metadata and editorial direction
Author: Amirali Fakhari; affiliation: Iran University of Science and Technology; instructor: Dr. Alaeian. Use English article metadata in paper/metadata.tex. Course name, date and institutional template not supplied; omit optional unknown fields. User wants a polished, results-centered article, not a catalog of work not done. Keep internal rejected alternatives and optional extensions in the evidence register; include only material limitations concisely in the report, with accurate scope and all relevant measured findings. No fabricated outcomes or inflated claims. No manuscript writing or new training in this metadata step.
