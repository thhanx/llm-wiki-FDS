---
type: concept
title: FDS MPI Cluster Execution
status: draft
created: 2026-07-03
updated: 2026-07-03
aliases:
  - FDS cluster execution
  - FDS MPI
sources:
  - [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]
  - [[sources/firemodels-linux-cluster-running|Installing and Running FDS on a Linux Cluster]]
  - [[sources/mpi-forum-documents|MPI Documents]]
  - [[sources/slurm-mpi-users-guide|Slurm MPI Users Guide and Documentation Index]]
tags:
  - fds
  - mpi
  - slurm
  - hpc
---

# FDS MPI Cluster Execution

## Summary

FDS MPI cluster execution should map the FDS mesh decomposition to MPI processes and launch those processes through the cluster scheduler's supported MPI integration.

## Details

- FDS MPI mode expects a multi-mesh input and commonly assigns each mesh to an MPI process.
- Cluster production runs should not run long jobs directly on the head node with a plain `fds` command.
- Official FDS examples provide SLURM and PBS job script patterns.
- For SLURM sites, the Slurm MPI Users Guide makes PMI/PMIx selection and `srun` integration central to accounting, affinity, and process tracking.
- FDS hardware guidance calls out shared disk access and network speed as relevant to MPI runs.

## Related

- [[concepts/fds-parallel-processing|FDS parallel processing]]
- [[concepts/fds-openmp-tuning|FDS OpenMP tuning]]
- [[concepts/fds-build-and-hpc-dependencies|FDS build and HPC dependencies]]

## Evidence

- [[sources/firemodels-linux-cluster-running|Installing and Running FDS on a Linux Cluster]]
- [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]
- [[sources/slurm-mpi-users-guide|Slurm MPI Users Guide and Documentation Index]]
- [[sources/mpi-forum-documents|MPI Documents]]

## Open Questions

- Which scheduler and MPI implementation are available on the target cluster?
- Should benchmark scripts default to `srun` or use site-specific launcher configuration?
