---
type: entity
title: Fire Dynamics Simulator
status: draft
created: 2026-07-03
updated: 2026-07-03
aliases:
  - FDS
sources:
  - [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]]
  - [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]
tags:
  - fds
  - software
  - cfd
---

# Fire Dynamics Simulator

## Summary

Fire Dynamics Simulator (FDS) is the target software for this wiki. Official NIST documentation describes it as a large-eddy simulation code for low-speed, fire-driven flows with emphasis on smoke and heat transport.

## Attributes

- Type: computational fluid dynamics simulation software.
- Official source: [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]].
- Source repository: [[entities/firemodels-fds-repository|firemodels/fds repository]].
- Current official release recorded on 2026-07-03: FDS 6.11.0.

## Relationships

- Uses [[concepts/fds-parallel-processing|FDS parallel processing]] through OpenMP and MPI.
- Cluster execution details are tracked in [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]].
- OpenMP tuning details are tracked in [[concepts/fds-openmp-tuning|FDS OpenMP tuning]].
- Build/dependency concerns are tracked in [[concepts/fds-build-and-hpc-dependencies|FDS build and HPC dependencies]].

## Evidence

- [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]]
- [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]]

## Open Questions

- Whether the optimization project will target release 6.11.0, `master`, or a forked development branch.
