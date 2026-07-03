---
type: concept
title: FDS OpenMP Tuning
status: draft
created: 2026-07-03
updated: 2026-07-03
aliases:
  - OMP_NUM_THREADS
  - OpenMP tuning
sources:
  - [[sources/firemodels-openmp-notes|OpenMP Notes]]
  - [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]
  - [[sources/openmp-api-specifications|OpenMP API Specifications]]
tags:
  - fds
  - openmp
  - tuning
---

# FDS OpenMP Tuning

## Summary

FDS OpenMP tuning should be conservative: avoid hyperthreading/SMT assignments, test modest thread counts, and combine OpenMP with MPI only when physical-core accounting is explicit.

## Details

- Official FDS OpenMP notes report that hyperthreading/SMT has been detrimental in FDS benchmarks.
- Practical guidance expects limited gains beyond about four OpenMP threads for many cases.
- Hybrid MPI/OpenMP should satisfy `P*T=C`, where `P` is MPI processes per machine, `T` is OpenMP threads per process, and `C` is physical cores.
- `OMP_NUM_THREADS` is the primary environment variable for thread count.
- `OMP_STACKSIZE` may need attention for OpenMP memory behavior.

## Related

- [[concepts/fds-parallel-processing|FDS parallel processing]]
- [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]]

## Evidence

- [[sources/firemodels-openmp-notes|OpenMP Notes]]
- [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]
- [[sources/openmp-api-specifications|OpenMP API Specifications]]

## Open Questions

- Whether target nodes expose SMT and whether job scripts can request physical cores only.
- Whether OpenMP profiling via OMPT or compiler-specific tools is in scope.
