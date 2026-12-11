---
name: Axolotl
slug: axolotl
rank: 42
website: https://axolotl.ai
description: Config-driven framework for fine-tuning language models, with YAML files describing the dataset, model, and training method.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: axolotl-ai-cloud/axolotl
logo: https://github.com/axolotl-ai-cloud.png?size=96
docs_url: https://docs.axolotl.ai
categories: [ml-frameworks]

tags: [fine-tuning, training, lora, yaml, python]
platforms: [linux]
languages: [python]
language: python
features:
  - One YAML file defines the full training run
  - Supports full fine-tuning, LoRA, QLoRA, and preference tuning
  - Multi-GPU and multi-node training with DeepSpeed and FSDP
  - Many dataset formats and chat templates
install: |
  pip install axolotl
---

Axolotl wraps Hugging Face libraries in a configuration-first workflow. You write a YAML file that names the base model, the dataset, the adapter settings, and the hyperparameters, then run one command. That makes experiments repeatable and easy to share or diff in version control.

It supports a broad set of training styles and scales to multiple GPUs and nodes using DeepSpeed or FSDP, which makes it more of a team tool than a notebook toy.

The learning curve is the config surface. There are many options, and mistakes often show up as a failed run hours later. If you want a smoother first experience, Unsloth is gentler. If you need control and reproducibility at scale, Axolotl is a dependable choice.
