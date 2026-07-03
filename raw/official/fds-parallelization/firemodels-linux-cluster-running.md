---
source_type: official_wiki
authority: firemodels/fds project
title: Installing and Running FDS on a Linux Cluster
url: https://github.com/firemodels/fds/wiki/Installing-and-Running-FDS-on-a-Linux-Cluster
raw_url: https://raw.githubusercontent.com/wiki/firemodels/fds/Installing-and-Running-FDS-on-a-Linux-Cluster.md
accessed: 2026-07-03
project_tags:
  - fds
  - linux-cluster
  - mpi
  - slurm
  - pbs
---

# Installing and Running FDS on a Linux Cluster

## Source Identity

This is an official firemodels/fds wiki page describing how to install and run FDS on a Linux compute cluster.

## Relevant Evidence Notes

- The page frames Linux clusters as a common platform for FDS simulations, with compute nodes controlled by a head node and batch queuing.
- It distinguishes users who only need precompiled binaries from users doing research or development who should clone the repository.
- It warns that running `fds` directly on a cluster head node launches only a single process and is not the intended mode for long cluster jobs.
- It provides example SLURM and PBS batch scripts for MPI execution.
- Example scripts set `OMP_NUM_THREADS=1` when not invoking OpenMP.
- SLURM example uses `srun` with node and task counts; PBS example uses `mpiexec -np`.
- It points to `Utilities/Scripts/qfds.sh`, a NIST-used helper that writes and submits PBS job scripts.

## Project Relevance

Use this for operational patterns: batch scripts, MPI launch commands, separation between debugging runs and production cluster runs, and explicit control of OpenMP thread count in MPI jobs.

## Follow-up Questions

- Will the target cluster use SLURM, PBS, or another scheduler?
- Should the project provide generated job scripts or integrate with `qfds.sh`?
