---
type: analysis
title: FDS Parallelization Source Map
status: draft
created: 2026-07-03
updated: 2026-07-03
sources:
  - [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]]
  - [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]
  - [[sources/firemodels-linux-cluster-running|Installing and Running FDS on a Linux Cluster]]
  - [[sources/firemodels-openmp-notes|OpenMP Notes]]
  - [[sources/firemodels-fds-compilation|FDS Compilation]]
  - [[sources/firemodels-release-notes-parallelization|FDS Release Notes - Parallelization-Relevant Entries]]
  - [[sources/openmp-api-specifications|OpenMP API Specifications]]
  - [[sources/mpi-forum-documents|MPI Documents]]
  - [[sources/slurm-mpi-users-guide|Slurm MPI Users Guide and Documentation Index]]
tags:
  - fds
  - parallelization
  - source-map
---

# FDS Parallelization Source Map

## Question

Which official and authoritative sources should seed an FDS optimization and parallelization project?

## Answer

Start with official FDS/NIST sources for software-specific behavior, then use standards and scheduler documentation to constrain portable implementation and cluster execution.

## Source Roles

| Role | Source |
| --- | --- |
| Official FDS entry point and current release | [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]] |
| FDS MPI/OpenMP behavior and hardware guidance | [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]] |
| Cluster run scripts and MPI launch examples | [[sources/firemodels-linux-cluster-running|Installing and Running FDS on a Linux Cluster]] |
| FDS OpenMP tuning policy | [[sources/firemodels-openmp-notes|OpenMP Notes]] |
| Source build and dependency workflow | [[sources/firemodels-fds-compilation|FDS Compilation]] |
| Recent parallelization risks and changes | [[sources/firemodels-release-notes-parallelization|FDS Release Notes - Parallelization-Relevant Entries]] |
| Shared-memory standard reference | [[sources/openmp-api-specifications|OpenMP API Specifications]] |
| Distributed-memory standard reference | [[sources/mpi-forum-documents|MPI Documents]] |
| Scheduler/MPI launch and affinity reference | [[sources/slurm-mpi-users-guide|Slurm MPI Users Guide and Documentation Index]] |

## Initial Project Implications

- Treat MPI mesh decomposition as the primary scaling path.
- Treat OpenMP as a controlled intra-node acceleration path, not a substitute for MPI scaling.
- Benchmark hybrid MPI/OpenMP combinations with physical-core accounting.
- Include high-mesh-count communication and MPI-IO behavior in regression tests.
- Make build provenance explicit: FDS version, compiler, MPI library, Hypre, Sundials, flags, scheduler, and hardware.

## Caveats

- Some FDS release notes refer to v7 beta behavior; project scope should decide whether beta features are included.
- Cluster launch details are site-specific. Official Slurm guidance should be adapted to the actual cluster's MPI plugin and policy.
- OpenMP/non-OpenMP numerical differences may need tolerance rules before optimization results can be accepted.

## Related

- [[concepts/fds-parallel-processing|FDS parallel processing]]
- [[concepts/fds-openmp-tuning|FDS OpenMP tuning]]
- [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]]
- [[concepts/fds-build-and-hpc-dependencies|FDS build and HPC dependencies]]
