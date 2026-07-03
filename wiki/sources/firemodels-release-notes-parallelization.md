---
type: source
title: FDS Release Notes - Parallelization-Relevant Entries
status: reviewed
created: 2026-07-03
updated: 2026-07-03
source_kind: official_wiki
raw_path: raw/official/fds-parallelization/firemodels-release-notes-parallelization.md
source_url: https://github.com/firemodels/fds/wiki/FDS-Release-Notes
authors:
  - firemodels/fds contributors
published:
tags:
  - fds
  - release-notes
  - mpi
  - openmp
  - regression
---

# FDS Release Notes - Parallelization-Relevant Entries

## Source

- Raw path: `raw/official/fds-parallelization/firemodels-release-notes-parallelization.md`
- URL: https://github.com/firemodels/fds/wiki/FDS-Release-Notes
- Accessed: 2026-07-03

## Summary

Official release-note source for recent FDS changes that affect MPI, OpenMP, parallel I/O, high mesh counts, and regression risk.

## Key Points

- FDS 6.11.0 was released on 2026-05-18 as a v7 beta.
- FDS 6.10.1 fixed an MPI communication issue for 500+ mesh cases.
- FDS 6.10.0 added OpenMP acceleration for heat and mass transfer boundary-condition computation.
- FDS 6.10.0 changed Smokeview file writing behavior around MPI Rank 0 and optional collective MPI-IO.
- Release notes identify known risks around OpenMP race-condition fixes and slight OpenMP/non-OpenMP numerical differences.

## Extracted Concepts

- [[concepts/fds-parallel-processing|FDS parallel processing]]
- [[concepts/fds-openmp-tuning|FDS OpenMP tuning]]
- [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]]

## Open Questions

- Should this project include 500+ mesh stress cases as a formal regression target?
