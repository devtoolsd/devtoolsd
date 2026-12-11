---
name: asdf
slug: asdf
rank: 46
website: https://asdf-vm.com
description: Extensible version manager that handles many languages and tools through plugins and a single .tool-versions file.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: asdf-vm/asdf
logo: https://github.com/asdf-vm.png?size=96
docs_url: https://asdf-vm.com/guide/getting-started.html
categories: [package-managers, dev-environments]

tags: [version-manager, plugins, polyglot, tool-versions]
platforms: [macos, linux]
languages: [go]
language: go
features:
  - One CLI for Node, Ruby, Python, Erlang, and more
  - .tool-versions file pins everything for a project
  - Large plugin ecosystem
  - Works with CI setups
install: |
  brew install asdf
---

asdf popularized the idea of one version manager for everything. Plugins teach it how to install Node, Ruby, Elixir, Terraform, and hundreds more, and a `.tool-versions` file records the versions each project needs. It is common in Elixir and Ruby shops.

Shims made it slow in some setups, and the project rewrote its core in Go to improve performance. Plugin quality varies.

mise reads the same `.tool-versions` file and is faster, so many people moved over. asdf remains a reasonable choice when your team already uses it and your setup works.
