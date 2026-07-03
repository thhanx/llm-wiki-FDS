# Index

Last updated: 2026-07-03

This is the content catalog for the FDS LLM wiki. Read this file first when answering questions or ingesting new sources.

## Start Here

- [[overview|Overview]] - Current high-level state of the wiki.

## Sources

- [[sources/nist-fds-smv-official-site|FDS-SMV Official Website and Downloads]] - Official NIST entry point for FDS-SMV releases, manuals, downloads, and project links.
- [[sources/fds-user-guide-parallel-processing|FDS User's Guide - Parallel Processing and Hardware Requirements]] - Official FDS manual source for OpenMP, MPI, hardware, and scaling behavior.
- [[sources/firemodels-linux-cluster-running|Installing and Running FDS on a Linux Cluster]] - Official firemodels/fds cluster execution guidance with SLURM and PBS patterns.
- [[sources/firemodels-openmp-notes|OpenMP Notes]] - Official FDS OpenMP tuning guidance, including thread counts, SMT, and hybrid MPI/OpenMP sizing.
- [[sources/firemodels-fds-compilation|FDS Compilation]] - Official FDS source-build guidance for compilers, MPI, Hypre, and Sundials.
- [[sources/firemodels-release-notes-parallelization|FDS Release Notes - Parallelization-Relevant Entries]] - Official release-note source for recent MPI/OpenMP/parallel-I/O changes and risks.
- [[sources/openmp-api-specifications|OpenMP API Specifications]] - Official OpenMP standards source for shared-memory parallel programming.
- [[sources/mpi-forum-documents|MPI Documents]] - Official MPI Forum standards source for distributed-memory parallel programming.
- [[sources/slurm-mpi-users-guide|Slurm MPI Users Guide and Documentation Index]] - Official Slurm scheduler documentation for MPI launch and PMI/PMIx integration.

## Concepts

- [[concepts/fds-parallel-processing|FDS Parallel Processing]] - FDS MPI/OpenMP model and core project-level parallelization tradeoffs.
- [[concepts/fds-openmp-tuning|FDS OpenMP Tuning]] - Thread-count, SMT, `OMP_NUM_THREADS`, and hybrid MPI/OpenMP guidance.
- [[concepts/fds-mpi-cluster-execution|FDS MPI Cluster Execution]] - Cluster scheduler, MPI launch, and multi-mesh process mapping guidance.
- [[concepts/fds-build-and-hpc-dependencies|FDS Build and HPC Dependencies]] - Reproducible source-build and dependency considerations for HPC optimization.

## Entities

- [[entities/fire-dynamics-simulator|Fire Dynamics Simulator]] - Target FDS simulation software.
- [[entities/firemodels-fds-repository|firemodels/fds repository]] - Official FDS source repository and project documentation hub.

## Analyses

- [[analyses/fds-parallelization-source-map|FDS Parallelization Source Map]] - Curated source map for the FDS optimization and parallelization project.

## Maintenance

- [[log|Log]] - Chronological record of wiki operations.
