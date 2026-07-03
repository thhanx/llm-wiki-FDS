---
type: entity
title: firemodels/fds repository
status: draft
created: 2026-07-03
updated: 2026-07-03
aliases:
  - firemodels/fds
sources:
  - [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]]
  - [[sources/firemodels-fds-compilation|FDS Compilation]]
  - [[sources/firemodels-release-notes-parallelization|FDS Release Notes - Parallelization-Relevant Entries]]
tags:
  - fds
  - github
  - source
---

# firemodels/fds repository

## Summary

`firemodels/fds` is the official GitHub repository for FDS source code, manuals, wiki pages, releases, validation and verification material, and build instructions.

## Attributes

- Type: official source repository.
- URL: https://github.com/firemodels/fds
- Contains manuals, source, build scripts, verification and validation cases, releases, and project wiki.

## Relationships

- Repository for [[entities/fire-dynamics-simulator|Fire Dynamics Simulator]].
- Source for [[concepts/fds-build-and-hpc-dependencies|FDS build and HPC dependencies]].
- Source for [[concepts/fds-parallel-processing|FDS parallel processing]] release-note risk tracking.

## Evidence

- [[sources/firemodels-fds-compilation|FDS Compilation]]
- [[sources/firemodels-release-notes-parallelization|FDS Release Notes - Parallelization-Relevant Entries]]

## Open Questions

- Whether project benchmark fixtures should come from `Verification/Timing_Benchmarks`, validation cases, or new project-specific cases.
