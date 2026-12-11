---
name: lm-evaluation-harness
slug: lm-evaluation-harness
rank: 58
website: https://github.com/EleutherAI/lm-evaluation-harness
description: EleutherAI's framework for running language models against hundreds of standard benchmarks with consistent settings.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: EleutherAI/lm-evaluation-harness
logo: https://github.com/EleutherAI.png?size=96
docs_url: https://github.com/EleutherAI/lm-evaluation-harness/tree/main/docs
categories: [llm-observability, testing]

tags: [llm, benchmarks, evals, research, python]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Hundreds of tasks including MMLU, HellaSwag, and GSM8K
  - Works with Hugging Face models, vLLM, and API endpoints
  - Few-shot and zero-shot settings
  - Reproducible runs with logged configuration
install: |
  pip install lm-eval
---

This is the evaluation harness behind a great deal of published model comparisons. You point it at a model, choose tasks, and it runs the benchmarks with standard prompts and metrics, so numbers from different labs can be lined up. It powered the original Hugging Face Open LLM Leaderboard.

It supports local Hugging Face models, vLLM, and hosted APIs, and tasks are defined in YAML so adding your own is straightforward.

Benchmark scores depend on prompt formatting and settings, and many popular benchmarks are now saturated or contaminated, so use it to compare models under identical conditions, not to crown a winner. It remains the standard tool for reproducible academic-style evaluation.
