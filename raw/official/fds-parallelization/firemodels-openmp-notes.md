---
source_type: official_wiki
authority: firemodels/fds project
title: OpenMP Notes
url: https://github.com/firemodels/fds/wiki/OpenMP-Notes
accessed: 2026-07-03
project_tags:
  - fds
  - openmp
  - tuning
  - hyperthreading
  - omp-num-threads
---

# OpenMP Notes

## Source Identity

This is an official firemodels/fds wiki page focused on FDS OpenMP behavior and tuning guidance.

## Relevant Evidence Notes

- FDS has included OpenMP parallelization in the default version since FDS 6.1.0.
- Unlike MPI, OpenMP does not require splitting the domain into separate meshes, but it is limited to one shared-memory machine.
- The page reports benchmark experience that hyperthreading/SMT has been detrimental to FDS OpenMP performance.
- Larger cell counts tend to see more OpenMP speedup, but performance eventually tops out depending on hardware details such as cache and memory bandwidth.
- It states MPI usually gives greater speedups than OpenMP for the same number of cores.
- For hybrid MPI/OpenMP, it recommends setting threads so that `P*T=C`, where `P` is MPI processes per machine, `T` is threads per process, and `C` is physical cores.
- It summarizes practical expectations: MPI usually provides greater speedup, about 2x speedup with 4 OpenMP threads, limited improvement beyond 4 threads, and avoiding hyperthreading.
- It documents `OMP_NUM_THREADS` and `OMP_STACKSIZE` as relevant environment variables.

## Project Relevance

Use this as the main source for OpenMP policy: default thread limits, hyperthreading avoidance, hybrid MPI/OpenMP core accounting, and test-matrix design for thread counts.

## Follow-up Questions

- Should benchmark automation explicitly disable SMT or only avoid assigning logical cores?
- Which thread counts should be included in the benchmark matrix: 1, 2, 4, 8, and node-specific values?
