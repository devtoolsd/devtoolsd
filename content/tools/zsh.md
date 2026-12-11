---
name: Zsh
slug: zsh
rank: 80
website: https://www.zsh.org
description: Powerful interactive shell with rich completion and customization, the default on macOS.
tool_type: cli
pricing: free
open_source: true
license: MIT-like
github: zsh-users/zsh
docs_url: https://zsh.sourceforge.io/Doc
categories: [shells]

tags: [shell, macos, completion, oh-my-zsh, unix]
platforms: [macos, linux]
languages: [c]
language: c
features:
  - Advanced tab completion and globbing
  - Themeable prompts and plugin frameworks
  - Mostly compatible with Bash scripts
  - Default shell on macOS since 2019
install: |
  brew install zsh
---

Zsh is the interactive shell most developers on a Mac use daily, since Apple made it the default in 2019. Its completion system is more capable than Bash's, with menus, descriptions, and context-aware suggestions, and its globbing patterns can do things that need `find` elsewhere.

Out of the box it is bare, which is why frameworks such as Oh My Zsh and prompt tools like Starship became popular. Be careful about heavy plugin setups, which slow terminal startup.

For scripts, stick to POSIX sh or Bash for portability, and use Zsh for the interactive experience. If you want smart behavior without configuration, fish is friendlier.
