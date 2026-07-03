---
type: source
title: Slurm MPI Users Guide and Documentation Index
status: reviewed
created: 2026-07-03
updated: 2026-07-03
source_kind: official_documentation
raw_path: raw/official/fds-parallelization/slurm-mpi-users-guide.md
source_url: https://slurm.schedmd.com/mpi_guide.html
authors:
  - SchedMD
published:
tags:
  - slurm
  - mpi
  - scheduler
  - hpc
---

# Slurm MPI Users Guide and Documentation Index

## Source

- Raw path: `raw/official/fds-parallelization/slurm-mpi-users-guide.md`
- URL: https://slurm.schedmd.com/mpi_guide.html
- Documentation index: https://slurm.schedmd.com/documentation.html
- Accessed: 2026-07-03

## Summary

Official Slurm documentation for MPI launch modes, PMI/PMIx selection, Open MPI and Intel MPI integration, and scheduler-controlled accounting and affinity.

## Key Points

- Slurm documents multiple MPI launch modes and warns against modes that bypass Slurm monitoring/control.
- `MpiDefault` and `srun --mpi=` control PMI/PMIx selection.
- Slurm and Open MPI support task launch using `srun`.
- Slurm describes Intel MPI `srun` mode as the best integrated with Slurm for process tracking, accounting, affinity, suspend/resume, and related features.

## Extracted Concepts

- [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]]

## Open Questions

- Which Slurm MPI plugin configuration is available on the target cluster?
