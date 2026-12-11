---
name: PyTorch Lightning
slug: pytorch-lightning
rank: 56
language: python
description: High-level framework that organizes PyTorch code and handles training loops, multi-GPU scaling, and logging.
logo: https://github.com/Lightning-AI.png?size=96
website: https://lightning.ai
github: Lightning-AI/pytorch-lightning
year: 2019
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [pytorch, deep-learning, training, python, research]
related_frameworks: [pytorch, transformers]
features:
  - "LightningModule separates model logic from engineering"
  - "Trainer handles loops, checkpoints, and mixed precision"
  - "Multi-GPU, multi-node, and TPU support with few changes"
  - "Integrations with common loggers"
install:
  pip: "pip install lightning"
---

Plain PyTorch gives you full control and a lot of boilerplate. PyTorch Lightning moves the repetitive parts, such as the training loop, device placement, checkpointing, and mixed precision, into a Trainer, so your code focuses on the model and the loss. Scaling to multiple GPUs becomes a configuration flag.

It is popular in research labs that want reproducible experiments without writing infrastructure, and it has a large collection of callbacks and logger integrations.

Some teams find the abstraction gets in the way when they need unusual training logic, and newer libraries cover the same ground. For standard supervised or self-supervised training, it saves a lot of tedious code.
