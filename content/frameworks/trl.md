---
name: TRL
slug: trl
rank: 58
language: python
description: Hugging Face library for training language models with supervised fine-tuning, preference optimization, and reinforcement learning methods like DPO and GRPO.
logo: https://github.com/huggingface.png?size=96
website: https://huggingface.co/docs/trl
github: huggingface/trl
year: 2020
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [fine-tuning, rlhf, dpo, grpo, llm]
related_frameworks: [transformers, peft, accelerate]
features:
  - "SFTTrainer for instruction tuning"
  - "DPO and other preference trainers"
  - "GRPO for reasoning-style reinforcement learning"
  - "Works with PEFT and vLLM"
install:
  pip: "pip install trl"
---

TRL, short for Transformer Reinforcement Learning, provides trainers for the post-training steps that turn a base model into an assistant. It covers supervised tuning, preference learning, and reinforcement learning with verifiable rewards.

Many open-source recipes for reasoning models build on it. The methods change quickly, so follow the release notes, and expect to spend time on data quality and evaluation.
