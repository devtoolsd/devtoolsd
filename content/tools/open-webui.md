---
name: Open WebUI
slug: open-webui
rank: 78
website: https://openwebui.com
description: Self-hosted web interface for chatting with Ollama and OpenAI-compatible models, with RAG, tools, and multi-user support.
tool_type: ai
pricing: free
open_source: true
github: open-webui/open-webui
logo: https://github.com/open-webui.png?size=96
docs_url: https://docs.openwebui.com
categories: [llm-platforms]

tags: [llm, chat-ui, self-hosted, rag, ollama, docker]
platforms: [web]
languages: [python, typescript]
language: python
features:
  - ChatGPT-style interface for local and hosted models
  - Document upload and retrieval-augmented generation
  - Users, roles, and shared prompts for teams
  - Tool and function calling, plus web search
  - Runs in Docker with a single command
install: |
  docker run -d -p 3000:8080 -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main
---

Open WebUI is the standard answer to "I run Ollama, now I want a nice interface for my team." It gives you a familiar chat window, model switching, uploaded documents, saved prompts, and user accounts, all hosted on your own server. Because it speaks the OpenAI API format, it also works with vLLM, LiteLLM, and commercial providers.

Features keep arriving at a fast pace: retrieval over your files, tool calling, web search, image generation hooks, and role-based access. For a small company that wants an internal chat tool without sending data to a vendor, it covers a lot.

The license changed from a plain BSD style to a custom one with branding restrictions, so read it before white-labeling the product for customers. For internal use it is straightforward.
