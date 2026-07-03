---
type: concept
title: FDS Build and HPC Dependencies
status: draft
created: 2026-07-03
updated: 2026-07-03
aliases:
  - FDS compilation
  - FDS build dependencies
sources:
  - [[sources/firemodels-fds-compilation|FDS Compilation]]
  - [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]]
tags:
  - fds
  - build
  - hpc
  - mpi
  - hypre
  - sundials
---

# FDS Build and HPC Dependencies

## Summary

FDS performance work needs reproducible builds. Official guidance identifies Fortran 2018, MPI, Hypre, Sundials, Intel oneAPI, GNU Fortran testing, and site-managed cluster MPI modules as build concerns.

## Details

- FDS source is Fortran 2018.
- Building FDS itself requires a Fortran compiler; building Hypre and Sundials requires C and C++ compilers.
- Official build guidance targets Intel oneAPI and also tests GNU Fortran.
- HPC builds link to MPI, Hypre, and Sundials.
- The accessed FDS compilation page pins Sundials `v7.5.0` and Hypre `v3.0.0`.
- Official binary bundles target x86-64 processors; non-x86-64 or custom optimization work may require source builds.

## Related

- [[concepts/fds-parallel-processing|FDS parallel processing]]
- [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]]
- [[entities/firemodels-fds-repository|firemodels/fds repository]]

## Evidence

- [[sources/firemodels-fds-compilation|FDS Compilation]]
- [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]]

## Open Questions

- Which exact compiler flags and optimization levels should be compared?
- Should Hypre/Sundials builds be treated as fixed dependencies or part of the optimization search space?
