# Log

Append-only chronological record of wiki operations.

## [2026-07-03] setup | Initialize LLM wiki structure

- Created the raw source layer, wiki layer, page templates, and maintenance script.
- Added `AGENTS.md` as the operating schema for Codex-based wiki maintenance.
- No FDS source material has been ingested yet.

## [2026-07-03] setup | Register local LLM wiki skills

- Added repository-local Codex skills under `.codex/skills/`.
- Registered `llm-wiki-ingest`, `llm-wiki-query`, and `llm-wiki-lint`.
- Skills are scoped to this repository and are not installed globally.

## [2026-07-03] ingest | Official FDS parallelization source set

- Registered official and authoritative raw source records under `raw/official/fds-parallelization/`.
- Added source pages for NIST FDS-SMV, FDS User Guide parallel processing, firemodels/fds Linux cluster execution, OpenMP notes, FDS compilation, FDS release notes, OpenMP specifications, MPI Forum documents, and Slurm MPI guidance.
- Added initial entity, concept, and analysis pages for the FDS optimization and parallelization project.
