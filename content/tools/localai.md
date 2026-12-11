---
name: LocalAI
slug: localai
rank: 46
website: https://localai.io
description: Self-hosted, OpenAI-compatible API server that runs language, image, and audio models locally on CPUs or GPUs.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: mudler/LocalAI
docs_url: https://localai.io/docs
categories: [llm-runtimes, llm-platforms]
tags: [self-hosted, openai-compatible, local, gguf, go]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Drop-in replacement for OpenAI-style endpoints
  - Multiple backends including llama.cpp and whisper.cpp
  - Text, image, speech, and embedding models
  - Docker images for CPU and GPU
install: |
  docker run -p 8080:8080 localai/localai:latest
---

LocalAI aims to be the API server that sits in front of everything you can run locally. You point existing OpenAI client code at it, and it routes to backends for text generation, image generation, speech-to-text, and embeddings.

It is a good fit for self-hosted setups that need one endpoint for several model types. Ollama is simpler for pure chat models, while LocalAI covers more modalities at the price of more configuration.
