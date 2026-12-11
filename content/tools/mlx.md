---
name: MLX
slug: mlx
rank: 62
website: https://ml-explore.github.io/mlx
description: Apple's array framework for machine learning on Apple silicon, with Python, Swift, and C++ APIs and an LLM toolkit in mlx-lm.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: ml-explore/mlx
logo: https://github.com/ml-explore.png?size=96
docs_url: https://ml-explore.github.io/mlx/build/html/index.html
categories: [llm-runtimes, ml-frameworks]

tags: [apple-silicon, ml, arrays, metal, unified-memory]
platforms: [macos]
company: Apple
features:
  - NumPy-like API with lazy computation and function transforms
  - Takes advantage of unified memory on M-series chips
  - mlx-lm runs, quantizes, and fine-tunes language models
  - APIs for Python, Swift, C++, and C
install: |
  pip install mlx mlx-lm
---

MLX is Apple's open-source array framework built for the unified memory on its own chips. The Python API looks like NumPy with a PyTorch-style layer on top, and arrays live in memory shared by CPU and GPU, so there is no copying between them. It computes lazily and supports automatic differentiation.

Most developers meet it through mlx-lm, a package that downloads, runs, quantizes, and fine-tunes language models on a Mac. It is often noticeably faster than other options on the same hardware, and LM Studio uses it as an engine.

It only makes sense on Apple silicon, and the ecosystem is smaller than PyTorch's. If you do ML on a Mac and want the best performance from your machine, learn MLX. If you ship to Linux servers, stick to PyTorch.
