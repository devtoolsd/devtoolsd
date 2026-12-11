---
name: Fabric
slug: fabric
rank: 38
website: https://github.com/danielmiessler/fabric
description: Open-source framework of reusable prompt patterns and a command-line tool for applying them to text, code, and web pages.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: danielmiessler/fabric
categories: [cli-utilities, llm-platforms]
tags: [prompts, patterns, cli, go, augmentation]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Large library of crowdsourced prompt patterns
  - Pipe any text through a pattern from the shell
  - Works with several model providers
  - Single Go binary
install: |
  go install github.com/danielmiessler/fabric/cmd/fabric@latest
---

Fabric collects prompts that people use repeatedly, such as summarize this article, extract wisdom, or explain this code, and stores them as patterns. You run `cat notes.txt | fabric --pattern summarize` and get a result without rewriting the prompt each time.

It is more of a prompt library with a convenient launcher than a heavy framework. Quality varies among patterns, so read the ones you rely on and adapt them to your needs.
