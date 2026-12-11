---
name: LM Studio
slug: lm-studio
rank: 78
website: https://lmstudio.ai
description: Desktop app for discovering, downloading, and chatting with local models, with a built-in OpenAI-compatible server and CLI.
tool_type: ai
pricing: free
open_source: false
docs_url: https://lmstudio.ai/docs
categories: [llm-runtimes]

tags: [llm, local, gui, mlx, gguf, api]
platforms: [macos, linux, windows]
features:
  - Model browser that searches Hugging Face
  - Chat interface with document attachments
  - Local server with OpenAI-compatible endpoints
  - MLX engine for fast inference on Apple silicon, plus llama.cpp
  - lms command-line tool and JavaScript and Python SDKs
install: |
  # download from lmstudio.ai
---

LM Studio is the friendliest on-ramp to local models if you prefer a window to a terminal. You search for a model, see which quantizations will fit in your memory, click download, and start chatting. The interface tells you what will and will not run on your machine, which is exactly the thing beginners struggle with.

It also works as a development tool. You can start a local server that mimics the OpenAI API, point your code or editor at it, and swap models without changing anything else. On Macs it can use Apple's MLX engine alongside llama.cpp.

The application is free to use, including at work, but it is closed source. If you want the full stack to be open, Jan and Ollama are the usual alternatives. Many developers keep LM Studio around as a model testing bench.
