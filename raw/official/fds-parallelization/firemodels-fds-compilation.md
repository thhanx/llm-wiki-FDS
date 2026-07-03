---
source_type: official_wiki
authority: firemodels/fds project
title: FDS Compilation
url: https://github.com/firemodels/fds/wiki/FDS-Compilation
raw_url: https://raw.githubusercontent.com/wiki/firemodels/fds/FDS-Compilation.md
accessed: 2026-07-03
project_tags:
  - fds
  - compilation
  - mpi
  - hypre
  - sundials
  - fortran
  - hpc
---

# FDS Compilation

## Source Identity

This is an official firemodels/fds wiki page describing how to compile FDS from source.

## Relevant Evidence Notes

- FDS is written in Fortran 2018.
- The project uses Intel oneAPI Base and HPC Toolkits, including Fortran compiler and MPI libraries, and also tests GNU Fortran.
- For HPC work, FDS may need to be built from scratch and linked with MPI, Hypre, and Sundials.
- Cluster MPI libraries are often managed by system administrators and loaded via modules.
- Building FDS itself needs a Fortran compiler; building Hypre and Sundials also needs C and C++ compilers.
- The wiki documents build targets such as `Build/impi_intel_linux` and `Build/ompi_gnu_osx`.
- The build script manages `$HYPRE_HOME` and `$SUNDIALS_HOME`, can build dependencies under `$FIREMODELS/libs`, and supports clean rebuild flags.
- As of the accessed page, FDS requires specific dependency versions: Sundials `v7.5.0` and Hypre `v3.0.0`.

## Project Relevance

Use this to plan reproducible performance builds, compiler/MPI matrix, dependency pinning, and build automation for optimization experiments.

## Follow-up Questions

- Should optimization work start from official build scripts or introduce a separate CMake/toolchain flow?
- Which compiler/MPI combinations are in scope: Intel MPI, Open MPI, MPICH, vendor MPI, or multiple?
