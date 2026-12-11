---
name: Weights & Biases
slug: weights-and-biases
rank: 66
website: https://wandb.ai
description: Experiment tracking, model registry, and evaluation tooling for machine learning teams, with the Weave toolkit for LLM applications.
tool_type: ai
pricing: freemium
open_source: false
github: wandb/wandb
logo: https://github.com/wandb.png?size=96
docs_url: https://docs.wandb.ai
categories: [ml-frameworks, llm-observability]
tags: [mlops, experiment-tracking, dashboards, llm, evals]
platforms: [web]
languages: [python]
language: python
features:
  - Log metrics, configs, and artifacts from training runs
  - Dashboards to compare experiments
  - Sweeps for hyperparameter search
  - Weave for tracing and evaluating LLM apps
install: |
  pip install wandb
---

If you train models, you quickly accumulate hundreds of runs and forget which settings produced which result. W&B records metrics, hyperparameters, and files as you train, and gives you charts to compare them. It integrates with PyTorch, Hugging Face, and Lightning with a line or two of code.

CoreWeave acquired the company in 2025. The client library is open source, while the hosted service is commercial. MLflow is the open alternative if you want to self-host everything.
