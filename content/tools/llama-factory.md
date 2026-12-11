---
name: LLaMA-Factory
slug: llama-factory
rank: 48
website: https://github.com/hiyouga/LlamaFactory
description: Unified framework with a web UI and CLI for fine-tuning hundreds of language models using LoRA, QLoRA, and full training.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: hiyouga/LlamaFactory
docs_url: https://llamafactory.readthedocs.io
categories: [ml-frameworks]
tags: [fine-tuning, lora, training, web-ui, python]
platforms: [linux, windows]
languages: [python]
language: python
features:
  - LlamaBoard web interface for no-code fine-tuning
  - Supervised, preference, and reinforcement training methods
  - Many model families and quantization options
  - Config-driven runs for reproducibility
install: |
  pip install llamafactory
---

LLaMA-Factory wraps the usual fine-tuning libraries behind one interface and keeps up with new open models quickly. You choose a model, a dataset, and a method, and either click through its web UI or run a YAML config.

It is popular in the open-source community and in teams in China, and the documentation includes many example recipes. Compare it with Unsloth for speed on small GPUs and Axolotl for config-heavy workflows.
