---
source_type: official_manual_source
authority: NIST / firemodels/fds
title: FDS User's Guide - parallel processing and hardware requirements
url: https://raw.githubusercontent.com/firemodels/fds/master/Manuals/FDS_User_Guide/FDS_User_Guide.tex
manual_page: https://pages.nist.gov/fds-smv/manuals.html
accessed: 2026-07-03
project_tags:
  - fds
  - user-guide
  - mpi
  - openmp
  - hardware
  - scaling
---

# FDS User's Guide - Parallel Processing and Hardware Requirements

## Source Identity

This raw source record targets the official FDS User's Guide LaTeX source in the firemodels/fds repository. The NIST manual page lists the current released PDF manuals.

## Relevant Evidence Notes

- FDS simulations can use multiple processing units on one computer or multiple computers on a network.
- The User's Guide distinguishes OpenMP and MPI as the two ways FDS runs in parallel.
- OpenMP can exploit multiple cores on one computer and does not require the computational domain to be split into multiple meshes.
- MPI requires a multi-mesh domain decomposition; commonly each mesh is assigned to an MPI process.
- MPI and OpenMP can be combined, for example by assigning MPI processes to computers and OpenMP threads to cores within each computer.
- The guide states most speedup is achieved by MPI; OpenMP can add further speedup but is limited.
- Hardware guidance includes at least 2 to 4 GB RAM per core, large disk requirements for output, shared disk access for MPI, and faster networks to reduce communication time.
- Scaling sections distinguish weak scaling and strong scaling. Strong scaling adds communication and mesh-boundary overhead as mesh count increases.
- The guide reports users can generally expect about a factor-of-2 speedup with 4 OpenMP cores in the documented benchmark context.

## Project Relevance

Use this as the primary FDS-specific technical basis for parallelization strategy, mesh decomposition, MPI/OpenMP tradeoffs, hardware sizing, and scaling experiments.

## Follow-up Questions

- Which FDS release and branch will the project target: current release, `master`, or a controlled fork?
- Which benchmark cases should represent the project's target workloads?
- What hardware profile should be assumed: single workstation, shared-memory node, or multi-node cluster?
