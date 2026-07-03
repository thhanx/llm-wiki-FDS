---
type: source
title: Installing and Running FDS on a Linux Cluster
status: reviewed
created: 2026-07-03
updated: 2026-07-03
source_kind: official_wiki
raw_path: raw/official/fds-parallelization/firemodels-linux-cluster-running.md
source_url: https://github.com/firemodels/fds/wiki/Installing-and-Running-FDS-on-a-Linux-Cluster
authors:
  - firemodels/fds contributors
published:
tags:
  - fds
  - linux-cluster
  - slurm
  - pbs
  - mpi
---

# Installing and Running FDS on a Linux Cluster

## Source

- Raw path: `raw/official/fds-parallelization/firemodels-linux-cluster-running.md`
- URL: https://github.com/firemodels/fds/wiki/Installing-and-Running-FDS-on-a-Linux-Cluster
- Raw URL: https://raw.githubusercontent.com/wiki/firemodels/fds/Installing-and-Running-FDS-on-a-Linux-Cluster.md
- Accessed: 2026-07-03

## Summary

Official operational guidance for installing and launching FDS on Linux clusters with batch schedulers.

## Key Points

- Production cluster runs should invoke MPI rather than just running `fds` on a head node.
- The page gives SLURM and PBS script patterns for multi-node, multi-process FDS jobs.
- It explicitly sets `OMP_NUM_THREADS=1` in examples where OpenMP is not being used.
- It identifies `Utilities/Scripts/qfds.sh` as a NIST-used helper for writing and submitting job scripts.

## Extracted Concepts

- [[concepts/fds-mpi-cluster-execution|FDS MPI cluster execution]]
- [[concepts/fds-parallel-processing|FDS parallel processing]]

## Open Questions

- Which scheduler and launcher should project automation support first?
