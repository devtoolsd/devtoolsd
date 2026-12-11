---
name: Oh My Zsh
slug: oh-my-zsh
rank: 72
website: https://ohmyz.sh
description: Community framework for managing Zsh configuration, with hundreds of plugins and themes.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: ohmyzsh/ohmyzsh
logo: https://github.com/ohmyzsh.png?size=96
docs_url: https://github.com/ohmyzsh/ohmyzsh/wiki
categories: [shells]

tags: [zsh, plugins, themes, shell, configuration]
platforms: [macos, linux]
languages: [shell]
language: bash
features:
  - Over a hundred bundled plugins for Git, Docker, and more
  - Themes and an auto-update mechanism
  - Aliases and helper functions
install: |
  sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
---

Oh My Zsh is the quickest way to make Zsh pleasant. One install command gives you themes, helpful aliases like `gst` for `git status`, and plugins that add completions for Git, Docker, kubectl, and many more tools.

Its popularity means nearly every tutorial assumes you have it. The downside is startup time. Loading many plugins can add noticeable delay, and some people prefer lighter frameworks like Zinit or just a minimal config with Starship.

If you are new to Zsh, it is a gentle on-ramp. Once you understand what you actually use, trimming the plugin list or moving to a hand-written config is a sensible next step.
