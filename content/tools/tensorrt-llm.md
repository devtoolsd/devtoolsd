---
name: TensorRT-LLM
slug: tensorrt-llm
rank: 50
website: https://nvidia.github.io/TensorRT-LLM
description: NVIDIA's library for optimizing and running large language models on NVIDIA GPUs, with quantization, batching, and speculative decoding.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: NVIDIA/TensorRT-LLM
logo: https://github.com/NVIDIA.png?size=96
docs_url: https://nvidia.github.io/TensorRT-LLM
categories: [llm-runtimes]
tags: [nvidia, inference, quantization, gpu, tensorrt]
platforms: [linux]
company: NVIDIA
languages: [cpp, python]
language: cpp
features:
  - Optimized kernels for NVIDIA GPUs
  - In-flight batching and paged KV cache
  - FP8 and INT4 quantization
  - Speculative decoding and multi-GPU parallelism
install: |
  pip install tensorrt_llm
---

TensorRT-LLM squeezes the most out of NVIDIA GPUs with hand-tuned kernels and aggressive quantization. For companies running a lot of inference on H100 and newer hardware, the gains in throughput and cost can justify its complexity.

It only runs on NVIDIA, and the build and conversion steps are more involved than with vLLM. Use it when you have stable models, large traffic, and engineers who can tune it.
