---
name: llama.cpp
slug: llama-cpp
rank: 91
website: https://github.com/ggml-org/llama.cpp
description: C/C++ inference engine that runs quantized language models on CPUs, Apple silicon, and GPUs, and the foundation for much of the local-LLM world.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: ggml-org/llama.cpp
logo: https://github.com/ggml-org.png?size=96
categories: [llm-runtimes]

tags: [llm, inference, quantization, gguf, c-plus-plus, local]
platforms: [macos, linux, windows]
languages: [cpp]
language: cpp
features:
  - GGUF model format with many quantization levels
  - Runs on CPU, Metal, CUDA, Vulkan, and other backends
  - llama-server provides an OpenAI-compatible HTTP API
  - Command-line tools for chat, benchmarking, and quantizing
  - Bindings for Python, Rust, Go, and more
install: |
  brew install llama.cpp
---

Georgi Gerganov wrote llama.cpp in early 2023 to prove that a large language model could run on a MacBook without a GPU cluster. It did, and the project became the base layer for a huge share of local inference. Ollama, LM Studio, Jan, and many others either embed it or follow its conventions, and the GGUF file format it introduced is how most quantized models are shared.

Using it directly is more hands-on than using its wrappers. You pick a quantization, choose how many layers go to the GPU, and run `llama-server` to expose an API. In return you get the newest model support first, fine control over memory use, and performance tuning that wrappers hide.

If you just want to chat with a model, start with Ollama or LM Studio. If you need to squeeze a model onto odd hardware, embed inference in your own app, or understand what the other tools are doing, llama.cpp is the place to go.
