---
name: Starship
slug: starship
rank: 74
website: https://starship.rs
description: Minimal, fast, and customizable cross-shell prompt that shows context such as Git branch, language versions, and cloud profile.
tool_type: cli
pricing: free
open_source: true
license: ISC
github: starship/starship
logo: https://github.com/starship.png?size=96
docs_url: https://starship.rs/config
categories: [shells]

tags: [prompt, rust, cross-shell, git, customization]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Works with Bash, Zsh, Fish, PowerShell, and Nushell
  - Shows Git status, runtime versions, and Kubernetes context
  - Configured in starship.toml
  - Written in Rust, so it renders quickly
install: |
  brew install starship
---

Starship gives every shell the same informative prompt. It detects your project, so you see the Git branch and status, the active Node, Python, or Rust version, the Kubernetes context, or the exit code of the last command, only when relevant. A single TOML file controls modules and colors.

Because it is a standalone Rust program, it is fast and avoids the slow shell scripts that older prompt frameworks use. It works the same in Zsh, Fish, Bash, and PowerShell, which helps if you move between machines.

You will want a patched Nerd Font for icons. Keep the prompt lean, since too much information slows your eyes more than your shell.
