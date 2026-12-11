---
name: Tabby
slug: tabby
rank: 40
website: https://www.tabbyml.com
description: Self-hosted AI coding assistant that provides code completion and chat from your own server and models.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: TabbyML/tabby
logo: https://github.com/TabbyML.png?size=96
docs_url: https://tabby.tabbyml.com/docs
categories: [ai-coding-agents]

tags: [autocomplete, self-hosted, rust, privacy, vscode]
platforms: [linux, macos, windows]
languages: [rust]
language: rust
features:
  - Runs on your own hardware with open code models
  - Editor plugins for VS Code, JetBrains, and Vim
  - Repository context for completions
  - Admin UI for teams
install: |
  docker run -it --gpus all -p 8080:8080 -v $HOME/.tabby:/data tabbyml/tabby serve --model StarCoder-1B --device cuda
---

Tabby is a self-hosted alternative to Copilot-style completion. You run a server on your own GPU, point editor plugins at it, and get completions and chat from open code models without any code leaving your network. It is written in Rust and ships as a Docker image.

Teams can index their repositories so suggestions reflect internal libraries, and an admin console handles users and settings.

The quality depends on the models you can afford to host, which usually trails the best commercial systems. For organizations with strict data rules, or for people who like owning their stack, the trade is worthwhile.
