---
name: Ray
slug: ray
rank: 70
language: python
description: Distributed computing framework for scaling Python and AI workloads, with libraries for training, tuning, serving, and data processing.
logo: https://github.com/ray-project.png?size=96
website: https://www.ray.io
github: ray-project/ray
year: 2017
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [distributed, python, ml, serving, training, anyscale]
related_frameworks: [pytorch, apache-spark]
features:
  - "Tasks and actors turn functions and classes into distributed ones"
  - "Ray Train, Tune, Serve, and Data libraries"
  - "Runs on laptops, Kubernetes, and cloud clusters"
  - "Widely used for LLM training and batch inference"
install:
  pip: "pip install ray"
---

Ray lets you scale Python by adding a decorator. A function becomes a remote task, a class becomes a stateful actor, and the scheduler spreads them across a cluster. The model is simple enough to learn in an hour and general enough to build serious systems.

On top of that core sit libraries for distributed training, hyperparameter search, model serving, and data processing. Many large AI labs and companies use it for orchestrating GPU clusters, and vLLM can run on it.

It is infrastructure with real operational weight. If you just need to parallelize a loop on one machine, multiprocessing or joblib is lighter. When your workload spans many nodes and mixes CPU and GPU stages, Ray is a well-regarded fit.
