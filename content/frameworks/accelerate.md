---
name: Accelerate
slug: accelerate
rank: 54
language: python
description: Hugging Face library that lets the same PyTorch training code run on CPU, single GPU, multi-GPU, TPU, or with mixed precision, with minimal changes.
logo: https://github.com/huggingface.png?size=96
website: https://huggingface.co/docs/accelerate
github: huggingface/accelerate
year: 2021
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [pytorch, distributed-training, mixed-precision, huggingface]
related_frameworks: [pytorch, transformers, pytorch-lightning]
features:
  - "Wrap your loop with an Accelerator object"
  - "DeepSpeed and FSDP integration"
  - "Launch CLI for multi-node jobs"
  - "Works under the Hugging Face Trainer"
install:
  pip: "pip install accelerate"
---

Accelerate removes much of the boilerplate of distributed training. You prepare your model, optimizer, and data loaders, and the same script scales from a laptop to a cluster.

It sits beneath the Trainer in Transformers and many open training scripts. For more structure, PyTorch Lightning offers a higher-level approach.
