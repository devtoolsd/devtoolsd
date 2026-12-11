---
name: nvm
slug: nvm
rank: 64
website: https://github.com/nvm-sh/nvm
description: Shell script that installs and switches between Node.js versions, one of the most common ways to manage Node.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: nvm-sh/nvm
logo: https://github.com/nvm-sh.png?size=96
docs_url: https://github.com/nvm-sh/nvm#readme
categories: [package-managers]

tags: [nodejs, versions, shell, bash]
platforms: [macos, linux]
languages: [shell]
language: bash
features:
  - nvm install and nvm use switch Node versions
  - Reads .nvmrc files
  - Installs LTS releases with aliases
  - Pure shell with no extra runtime
install: |
  curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/master/install.sh | bash
---

nvm is the tool most Node tutorials tell you to install. It adds a shell function that downloads Node versions into your home directory and switches between them, and an `.nvmrc` file lets a project declare its version. It requires no admin rights.

Because it loads as shell code at startup, it can slow down terminal startup noticeably, and people often lazy-load it. It does not work on Windows, where nvm-windows is a separate project.

Alternatives like fnm and mise are faster, and Node's own Corepack handles package manager versions. nvm remains simple and ubiquitous, which is why documentation still points to it.
