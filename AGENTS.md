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
