---
name: Qwen Code
slug: qwen-code
rank: 68
website: https://qwenlm.github.io/qwen-code-docs
description: Alibaba's open-source terminal coding agent, adapted from Gemini CLI and tuned for the Qwen3-Coder models.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: QwenLM/qwen-code
logo: https://github.com/QwenLM.png?size=96
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, alibaba, qwen, gemini-cli-fork]
platforms: [macos, linux, windows]
company: Alibaba Cloud
languages: [typescript]
language: typescript
features:
  - Terminal agent for editing, searching, and running commands
  - Tuned prompts and tool formats for Qwen coder models
  - Works with any OpenAI-compatible endpoint, so local models are fine
  - Large-repo context handling
install: |
  npm install -g @qwen-code/qwen-code
---

Qwen Code is Alibaba's terminal agent, and it is openly a fork of Gemini CLI, adjusted to get the best out of the Qwen3-Coder family. Having Gemini CLI's scaffolding means the interface, tools, and context handling feel familiar, while the prompts and parsers are tuned for Qwen's function-calling quirks.

The most practical reason to use it is flexibility. It speaks to any OpenAI-compatible endpoint, so you can run Qwen models locally through Ollama or vLLM, or point at a hosted API. The free OAuth tier that once came with it was retired in April 2026, so plan on an API key, a paid plan, or self-hosting.

With Gemini CLI itself being retired, Qwen Code has become the best-known maintained descendant of that codebase. If you want a Gemini CLI style tool that is still open and moving, this is the one.
