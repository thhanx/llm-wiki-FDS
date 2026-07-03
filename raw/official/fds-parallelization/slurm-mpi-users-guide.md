---
source_type: official_documentation
authority: SchedMD / Slurm Workload Manager
title: Slurm MPI Users Guide and documentation index
url: https://slurm.schedmd.com/mpi_guide.html
documentation_index: https://slurm.schedmd.com/documentation.html
accessed: 2026-07-03
project_tags:
  - slurm
  - mpi
  - scheduler
  - hpc
  - resource-binding
---

# Slurm MPI Users Guide and Documentation Index

## Source Identity

This source record targets the official Slurm Workload Manager documentation and MPI Users Guide from SchedMD.

## Relevant Evidence Notes

- Slurm's documentation index includes user guides for command summaries, man pages, job arrays, CPU management, MPI/UPC, multi-core and multi-threaded architectures, and resource binding.
- The MPI Users Guide identifies three MPI launch modes: direct task launch with PMI/PMIx, allocation followed by `mpirun` using Slurm infrastructure, and allocation followed by `mpirun` using another mechanism such as SSH.
- The guide says launching by mechanisms outside Slurm monitoring/control is not recommended because it may prevent desired CPU binding and accounting behavior.
- `MpiDefault` and `srun --mpi=` control PMI selection for Slurm jobs.
- The guide says current Slurm and Open MPI versions support launching tasks using `srun`.
- For Open MPI, using Slurm PMI/PMIx integration enables Slurm accounting and affinity features.
- For Intel MPI, Slurm documents both Hydra `mpirun` and `srun`; it describes the `srun` method as best integrated with Slurm.

## Project Relevance

Use this to design FDS job launch wrappers, MPI launch policy, scheduler integration, CPU binding, and accounting-friendly benchmark scripts.

## Follow-up Questions

- Which Slurm version and MPI plugin configuration will the target cluster use?
- Should the project standardize on `srun`, `mpiexec`, or support both based on site configuration?
