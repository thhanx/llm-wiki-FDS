---
type: source
title: FDS Compilation
status: reviewed
created: 2026-07-03
updated: 2026-07-03
source_kind: official_wiki
raw_path: raw/official/fds-parallelization/firemodels-fds-compilation.md
source_url: https://github.com/firemodels/fds/wiki/FDS-Compilation
authors:
  - firemodels/fds contributors
published:
tags:
  - fds
  - compilation
  - hpc
  - mpi
  - hypre
  - sundials
---

# FDS Compilation

## Source

- Raw path: `raw/official/fds-parallelization/firemodels-fds-compilation.md`
- URL: https://github.com/firemodels/fds/wiki/FDS-Compilation
- Raw URL: https://raw.githubusercontent.com/wiki/firemodels/fds/FDS-Compilation.md
- Accessed: 2026-07-03

## Summary

Official FDS source-build guidance, including compilers, MPI libraries, Hypre, Sundials, and build target structure.

## Key Points

- FDS is Fortran 2018.
- Official compilation guidance centers on Intel oneAPI and also tests GNU Fortran.
- HPC builds depend on MPI, Hypre, and Sundials.
- Cluster MPI is usually managed by local administrators and loaded through modules.
- Dependency versions called out on the accessed page: Sundials `v7.5.0`, Hypre `v3.0.0`.

## Extracted Concepts

- [[concepts/fds-build-and-hpc-dependencies|FDS build and HPC dependencies]]
- [[concepts/fds-parallel-processing|FDS parallel processing]]

## Open Questions

- Which compiler/MPI matrix should be benchmarked?
