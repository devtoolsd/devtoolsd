---
name: Unsloth
slug: unsloth
rank: 58
website: https://unsloth.ai
description: Library for fine-tuning and reinforcement learning on language models with much lower memory use and faster training.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: unslothai/unsloth
logo: https://github.com/unslothai.png?size=96
docs_url: https://docs.unsloth.ai
categories: [ml-frameworks]

tags: [fine-tuning, lora, quantization, training, python]
platforms: [linux, windows]
languages: [python]
language: python
features:
  - Hand-optimized kernels that speed up training and cut VRAM use
  - LoRA and QLoRA fine-tuning of popular open models
  - Reinforcement learning recipes such as GRPO
  - Free Colab and Kaggle notebooks
  - Exports to GGUF for llama.cpp and Ollama
install: |
  pip install unsloth
---

Unsloth made fine-tuning approachable for people without a rack of GPUs. By rewriting key operations by hand it reduces memory use and speeds up training, so you can fine-tune a mid-sized model on a single consumer card or a free notebook session. It supports LoRA and QLoRA, plus newer reinforcement learning methods.

The workflow is friendly: load a model, attach adapters, train on your dataset, then export to GGUF to run in Ollama or llama.cpp. The notebooks cover many popular models and make a good tutorial in themselves.

Fine-tuning is still hard to get right, and good data matters more than tooling. Unsloth removes the infrastructure pain, not the need to think about what you are teaching the model. The core is open source, with paid options for larger scale.
