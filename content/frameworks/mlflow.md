---
name: MLflow
slug: mlflow
rank: 68
language: python
description: Open-source platform for managing the machine learning lifecycle, including experiment tracking, model registry, and now LLM tracing.
logo: https://github.com/mlflow.png?size=96
website: https://mlflow.org
github: mlflow/mlflow
year: 2018
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [mlops, experiment-tracking, model-registry, python, llm]
related_frameworks: [pytorch, scikit-learn, tensorflow]
features:
  - "Tracking of parameters, metrics, and artifacts"
  - "Model registry with stages and versions"
  - "Packaging and serving of models"
  - "Tracing and evaluation for GenAI apps"
install:
  pip: "pip install mlflow"
---

MLflow gives you a place to record what you ran. Log parameters, metrics, and files from a training script, and a web UI lets you compare runs side by side. When a model is good enough, you register it, version it, and deploy it from the same system.

It is framework-neutral, working with scikit-learn, PyTorch, TensorFlow, and Hugging Face. More recently it added tracing and evaluation features for LLM applications, so it covers generative work as well.

It is infrastructure you have to host, though Databricks offers a managed version. Alternatives like Weights & Biases offer slicker experiment dashboards. MLflow's draw is that it is open source, widely supported, and enough for most teams.
