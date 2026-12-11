---
name: DeepSpeed
slug: deepspeed
rank: 52
language: python
description: Deep learning optimization library that makes distributed training of very large models efficient, with the ZeRO memory optimizer and inference kernels.
logo: https://github.com/deepspeedai.png?size=96
website: https://www.deepspeed.ai
github: deepspeedai/DeepSpeed
year: 2020
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [distributed-training, zero, pytorch, gpu, llm]
related_frameworks: [pytorch, accelerate, pytorch-lightning]
features:
  - "ZeRO partitions optimizer state, gradients, and parameters"
  - "Offload to CPU and NVMe"
  - "Mixed precision and pipeline parallelism"
  - "Inference optimizations"
install:
  pip: "pip install deepspeed"
---

DeepSpeed came out of Microsoft Research and made training models with billions of parameters possible on limited hardware. ZeRO splits memory use across GPUs, so each only holds a slice.

It integrates with Accelerate and Lightning. Configuration is intricate, and PyTorch's built-in FSDP now covers many of the same cases, so choose based on your scale and tooling.
