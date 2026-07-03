---
type: concept
title: FDS Parallel Processing
status: draft
created: 2026-07-03
updated: 2026-07-03
aliases:
  - FDS parallelization
  - FDS MPI/OpenMP
sources:
  - [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]
  - [[sources/firemodels-openmp-notes|OpenMP Notes]]
  - [[sources/firemodels-release-notes-parallelization|FDS Release Notes - Parallelization-Relevant Entries]]
tags:
  - fds
  - mpi
  - openmp
  - optimization
---

# FDS Parallel Processing

## Summary

FDS parallel processing is built around OpenMP for shared-memory parallelism and MPI for multi-mesh distributed-memory runs. Official FDS guidance frames MPI as the primary path to large speedups, with OpenMP useful for additional intra-node acceleration under controlled thread counts.

## Details

- OpenMP does not require mesh decomposition but is limited to one shared-memory machine.
- MPI requires multi-mesh domain decomposition; meshes are mapped to MPI processes.
- MPI and OpenMP can be combined, but physical-core accounting matters.
- Strong scaling can be limited by MPI communication and additional mesh-boundary work.
- Recent release notes identify parallelization-sensitive regression areas: high mesh counts, OpenMP race conditions, and MPI gather/parallel I/O behavior.

## Related

- [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]]
- [[concepts/fds-openmp-tuning|FDS OpenMP tuning]]
- [[concepts/fds-build-and-hpc-dependencies|FDS build and HPC dependencies]]
- [[analyses/fds-parallelization-source-map|FDS Parallelization Source Map]]

## Evidence

- [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]
- [[sources/firemodels-openmp-notes|OpenMP Notes]]
- [[sources/firemodels-release-notes-parallelization|FDS Release Notes - Parallelization-Relevant Entries]]

## Open Questions

- What balance of MPI ranks and OpenMP threads is optimal for the target cases and hardware?
- What numerical tolerance should define acceptable OpenMP/non-OpenMP differences?
