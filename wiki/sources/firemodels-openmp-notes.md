---
type: source
title: OpenMP Notes
status: reviewed
created: 2026-07-03
updated: 2026-07-03
source_kind: official_wiki
raw_path: raw/official/fds-parallelization/firemodels-openmp-notes.md
source_url: https://github.com/firemodels/fds/wiki/OpenMP-Notes
authors:
  - firemodels/fds contributors
published:
tags:
  - fds
  - openmp
  - tuning
---

# OpenMP Notes

## Source

- Raw path: `raw/official/fds-parallelization/firemodels-openmp-notes.md`
- URL: https://github.com/firemodels/fds/wiki/OpenMP-Notes
- Accessed: 2026-07-03

## Summary

Official FDS project note on OpenMP limitations, expected speedups, hybrid MPI/OpenMP sizing, and thread-related environment variables.

## Key Points

- OpenMP is shared-memory parallelism and is limited to one machine, while MPI can use multiple machines.
- FDS OpenMP benchmarks have found hyperthreading/SMT detrimental.
- Practical guidance emphasizes modest OpenMP thread counts, often around four threads.
- Hybrid MPI/OpenMP should account for physical cores using `P*T=C`.
- `OMP_NUM_THREADS` controls OpenMP thread count; `OMP_STACKSIZE` may matter for OpenMP runs.

## Extracted Concepts

- [[concepts/fds-openmp-tuning|FDS OpenMP tuning]]
- [[concepts/fds-parallel-processing|FDS parallel processing]]

## Open Questions

- How should this project verify OpenMP numerical consistency relative to non-OpenMP builds?
