---
type: source
title: FDS User's Guide - Parallel Processing and Hardware Requirements
status: reviewed
created: 2026-07-03
updated: 2026-07-03
source_kind: official_manual_source
raw_path: raw/official/fds-parallelization/fds-user-guide-parallel-processing.md
source_url: https://raw.githubusercontent.com/firemodels/fds/master/Manuals/FDS_User_Guide/FDS_User_Guide.tex
authors:
  - NIST
  - firemodels/fds contributors
published:
tags:
  - fds
  - mpi
  - openmp
  - scaling
---

# FDS User's Guide - Parallel Processing and Hardware Requirements

## Source

- Raw path: `raw/official/fds-parallelization/fds-user-guide-parallel-processing.md`
- URL: https://raw.githubusercontent.com/firemodels/fds/master/Manuals/FDS_User_Guide/FDS_User_Guide.tex
- Manual page: https://pages.nist.gov/fds-smv/manuals.html
- Accessed: 2026-07-03

## Summary

Primary FDS-specific source for how FDS uses OpenMP and MPI, what hardware it expects, and how to reason about parallel scaling.

## Key Points

- FDS has two parallel execution modes: OpenMP for shared-memory use on a single machine and MPI for multi-mesh distributed processing.
- MPI requires domain decomposition into meshes; commonly each mesh maps to an MPI process.
- MPI and OpenMP can be combined, but the guide frames MPI as the main contributor to speedup.
- Strong scaling can be limited by additional inter-process communication and extra mesh-boundary work.
- Hardware guidance includes memory per core, storage size, shared disk access for MPI, and network speed.

## Extracted Entities

- [[entities/fire-dynamics-simulator|Fire Dynamics Simulator]]

## Extracted Concepts

- [[concepts/fds-parallel-processing|FDS parallel processing]]
- [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]]
- [[concepts/fds-openmp-tuning|FDS OpenMP tuning]]

## Open Questions

- Which benchmark cases should represent this project's target FDS workloads?
