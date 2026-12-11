---
name: Gum
slug: gum
rank: 42
website: https://github.com/charmbracelet/gum
description: Adds interactive prompts, spinners, filters, and styled output to shell scripts without writing any Go.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: charmbracelet/gum
logo: https://github.com/charmbracelet.png?size=96
docs_url: https://github.com/charmbracelet/gum#readme
categories: [cli-utilities]

tags: [shell, tui, scripting, go, charm]
platforms: [macos, linux, windows]
company: Charm
languages: [go]
language: go
features:
  - gum choose, filter, input, and confirm for user prompts
  - Spinners and progress for long tasks
  - Styled text and borders
  - Single binary used from any shell script
install: |
  brew install gum
---

Gum gives shell scripts a user interface. A line like `gum choose staging production` shows a menu, `gum confirm` asks yes or no, and `gum spin` wraps a slow command in a spinner. The result is a script that feels like a proper tool without a rewrite in another language.

It outputs plain values to standard output, so it composes with the rest of your shell logic. Styling commands let you add colors and borders for friendlier messages.

It is best for personal and team scripts such as deploy helpers and project setup wizards. Scripts that run unattended in CI should not depend on interactive prompts, so keep a non-interactive path.
