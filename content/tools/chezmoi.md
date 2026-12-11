---
name: chezmoi
slug: chezmoi
rank: 52
website: https://www.chezmoi.io
description: Manages your dotfiles across multiple machines with templates, encryption, and password manager integration.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: twpayne/chezmoi
docs_url: https://www.chezmoi.io/user-guide/setup
categories: [cli-utilities, dev-environments]

tags: [dotfiles, configuration, templates, go, secrets]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Keeps dotfiles in a Git repository
  - Templates handle differences between machines
  - Integrates with 1Password, Bitwarden, and others for secrets
  - Single binary with no dependencies
install: |
  brew install chezmoi
---

Dotfiles tend to multiply and drift across machines. chezmoi keeps them in a Git repo, applies them to your home directory, and uses templates so the same files can differ slightly between a work laptop and a personal one. A new machine is set up with one command.

It can encrypt files and pull secrets from password managers such as 1Password and Bitwarden, so you do not commit tokens. It also handles Windows, which many dotfile tools ignore.

Compared with a plain bare Git repo or GNU Stow, it has more concepts to learn, but they pay off if you manage more than one environment. It is a good companion to Homebrew bundles and mise.
