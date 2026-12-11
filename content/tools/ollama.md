---
name: Ollama
slug: ollama
rank: 92
website: https://ollama.com
description: The easiest way to download and run open-weight language models locally, with a simple CLI and an OpenAI-compatible API.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: ollama/ollama
logo: https://github.com/ollama.png?size=96
docs_url: https://github.com/ollama/ollama/tree/main/docs
categories: [llm-runtimes]

tags: [llm, local, inference, models, api, go]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - "One-command model downloads: ollama run <model>"
  - REST API on localhost with an OpenAI-compatible endpoint
  - Modelfiles for custom system prompts and parameters
  - Uses Metal, CUDA, and ROCm acceleration where available
  - Integrations with most editors and agent tools
install: |
  brew install ollama
  # or on Linux
  curl -fsSL https://ollama.com/install.sh | sh
---

Ollama made running a model on your own laptop feel like installing any other developer tool. You run `ollama run` with a model name, it downloads the weights, and a chat prompt appears. Behind that sits a local server on port 11434 that other programs can talk to, including an OpenAI-compatible endpoint, which is why nearly every coding agent and chat front end lists it as a provider.

It is a good fit for experimenting, for privacy-sensitive work, and for offline use. Modelfiles let you bake in a system prompt or tweak sampling parameters, and the model library covers the main open-weight families like Llama, Qwen, Gemma, and DeepSeek.

You pay in hardware instead of tokens. A 7B model is comfortable on a modern laptop, while the large ones want serious memory. If you need maximum throughput for many users, vLLM is the better engine, but for one developer on one machine Ollama is usually the answer.
