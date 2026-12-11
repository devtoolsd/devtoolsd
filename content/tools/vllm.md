---
name: vLLM
slug: vllm
rank: 88
website: https://vllm.ai
description: High-throughput, memory-efficient inference and serving engine for large language models, built around PagedAttention.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: vllm-project/vllm
logo: https://github.com/vllm-project.png?size=96
docs_url: https://docs.vllm.ai
categories: [llm-runtimes]

tags: [llm, serving, inference, gpu, pagedattention, python]
platforms: [linux]
languages: [python]
language: python
features:
  - PagedAttention for efficient KV-cache memory use
  - Continuous batching of incoming requests
  - OpenAI-compatible server
  - Tensor and pipeline parallelism across GPUs
  - Quantization, speculative decoding, and multi-LoRA serving
install: |
  pip install vllm
---

vLLM is what many companies run when they host open models for real traffic. It started at UC Berkeley with PagedAttention, a trick that manages the attention cache like virtual memory pages, which cut waste and let a single GPU serve far more concurrent requests. Continuous batching and a long list of optimizations since then have kept it near the front for throughput.

You start it with one command and get an OpenAI-compatible HTTP server, so existing client code works unchanged. It scales across GPUs, supports most popular model architectures, and handles quantized weights and LoRA adapters.

It is aimed at servers with NVIDIA, AMD, or similar accelerators and is not what you install to chat on a laptop. For that, use Ollama or llama.cpp. For a production endpoint or a research cluster, vLLM is a safe default, with SGLang as the main rival.
