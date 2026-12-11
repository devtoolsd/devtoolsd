---
name: NVIDIA Triton Inference Server
slug: triton-inference-server
rank: 46
website: https://developer.nvidia.com/triton-inference-server
description: Open-source inference server that serves models from many frameworks on GPUs and CPUs, with batching and model ensembles.
tool_type: ai
pricing: free
open_source: true
license: BSD-3-Clause
github: triton-inference-server/server
logo: https://github.com/triton-inference-server.png?size=96
docs_url: https://docs.nvidia.com/deeplearning/triton-inference-server
categories: [llm-runtimes, ml-frameworks]
tags: [inference, nvidia, serving, gpu, batching]
platforms: [linux]
company: NVIDIA
languages: [cpp]
language: cpp
features:
  - Serves PyTorch, TensorFlow, ONNX, and TensorRT models
  - Dynamic batching and concurrent model execution
  - HTTP and gRPC endpoints with metrics
  - Model ensembles for multi-step pipelines
install: |
  docker pull nvcr.io/nvidia/tritonserver:latest
---

Triton is the standard for serving many kinds of models on NVIDIA hardware, especially computer vision, speech, and recommendation systems. It batches requests dynamically, runs multiple models at once, and exposes Prometheus metrics.

For large language models, teams more often use vLLM, SGLang, or TensorRT-LLM, which Triton can host through a backend. It is production infrastructure, with real configuration effort.
