---
name: Homebrew
slug: homebrew
rank: 92
website: https://brew.sh
description: The de facto package manager for macOS and Linux, installing command-line tools and desktop apps with one command.
tool_type: build
pricing: free
open_source: true
license: BSD-2-Clause
github: Homebrew/brew
logo: https://github.com/Homebrew.png?size=96
docs_url: https://docs.brew.sh
categories: [package-managers]

tags: [macos, linux, packages, casks, formulae]
platforms: [macos, linux]
languages: [ruby]
language: ruby
features:
  - Formulae install command-line tools and libraries
  - Casks install GUI apps like VS Code and Docker
  - brew bundle with a Brewfile recreates a setup
  - Taps add third-party repositories
install: |
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
---

Homebrew fills the gap that macOS left. Formulae build or download command-line software, casks install full applications, and everything lives under its own prefix so it does not clash with the system. Most install instructions you find online for Mac begin with `brew install`.

A Brewfile lists everything you use, and `brew bundle` recreates it on a new machine, which makes it a nice way to document your setup. It also runs on Linux, and the project is led by volunteers with funding from sponsors.

It is not a language version manager, so use mise, nvm, or uv for pinning runtimes per project. Be mindful of upgrades that bump major versions of dependencies, and `brew pin` is available when you need stability.
