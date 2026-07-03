---
source_type: official_wiki
authority: firemodels/fds project
title: FDS Release Notes - parallelization-relevant entries
url: https://github.com/firemodels/fds/wiki/FDS-Release-Notes
accessed: 2026-07-03
project_tags:
  - fds
  - release-notes
  - mpi
  - openmp
  - parallel-io
  - regression-risk
---

# FDS Release Notes - Parallelization-Relevant Entries

## Source Identity

This is the official firemodels/fds release notes wiki page. It tracks release changes, bug fixes, known issues, and upcoming notes.

## Relevant Evidence Notes

- FDS 6.11.0 was released as a v7 beta on 2026-05-18.
- FDS 6.11.0 major changes include mesh refinement with the UGLMAT solver.
- FDS 6.11.0 notes say unstructured geometry and 3D heat transfer remain beta, and continuous integration migrated to Python.
- FDS 6.10.1 fixed an MPI communication issue when using large numbers of meshes, identified as 500+ meshes.
- FDS 6.10.0 added OpenMP acceleration capability to heat and mass transfer boundary-condition computation.
- FDS 6.10.0 changed Smokeview file writing behavior: a single `CHID.smv` file is written by MPI Rank 0 by default, with an option for collective MPI-IO using `SMV_PARALLEL_WRITE=T` on `DUMP`.
- FDS 6.10.0 notes mention simulations over 500 cores sometimes stopped due to a hang in an MPI gather operation; the note says this was fixed in latest source code but not in the 6.10.0 release.
- FDS 6.10.0 known issues mention OpenMP race-condition fixes after release and possible slight differences between OpenMP and non-OpenMP results due to loop optimization.

## Project Relevance

Use this for risk tracking. Parallelization work should explicitly test high mesh counts, MPI gather/gather-like paths, OpenMP/non-OpenMP reproducibility, MPI-IO behavior, and beta features if they are in scope.

## Follow-up Questions

- Should the project include regression cases for 500+ mesh communication behavior?
- Should OpenMP numerical-difference tolerance be documented for project acceptance tests?
