---
name: Dask
slug: dask
rank: 50
language: python
description: Flexible library for parallel computing in Python that scales NumPy, pandas, and custom workloads from a laptop to a cluster.
logo: https://github.com/dask.png?size=96
website: https://www.dask.org
github: dask/dask
year: 2014
pricing: free
open_source: true
license: BSD-3-Clause
tool_type: data
tags: [parallel, distributed, pandas, numpy, big-data]
related_frameworks: [pandas, ray, apache-spark]
features:
  - "Dask DataFrame and Array mirror pandas and NumPy"
  - "Task scheduler for custom graphs"
  - "Runs on a single machine or Kubernetes"
  - "Dashboard to watch tasks"
install:
  pip: "pip install dask[complete]"
---

Dask is for the moment pandas runs out of memory. Its DataFrame splits data into chunks and processes them in parallel, using familiar syntax, and it can spill to disk.

Polars and DuckDB handle many medium-sized jobs on one machine faster, so try them first. Dask is valuable when you need a cluster or have complex Python workflows.
