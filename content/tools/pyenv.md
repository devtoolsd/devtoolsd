---
name: pyenv
slug: pyenv
rank: 52
website: https://github.com/pyenv/pyenv
description: Lets you install and switch between multiple Python versions per project or globally using shims.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: pyenv/pyenv
logo: https://github.com/pyenv.png?size=96
docs_url: https://github.com/pyenv/pyenv#readme
categories: [package-managers]

tags: [python, versions, shims, shell]
platforms: [macos, linux]
languages: [shell]
language: bash
features:
  - Install many CPython versions side by side
  - Choose versions globally, per shell, or per directory
  - Plugin ecosystem such as pyenv-virtualenv
  - Pure shell, no Python needed to run it
install: |
  brew install pyenv
---

pyenv builds and installs different Python versions and uses shims to pick the right one based on a `.python-version` file in the project directory. It keeps your system Python untouched, which is important on Linux and macOS where system tools depend on it.

Compiling from source can fail if system libraries such as OpenSSL are missing, which is the most common stumbling block for beginners.

uv now installs and manages Python versions much faster, using prebuilt interpreters, and mise can do the same alongside other languages. pyenv still works fine and is common in older documentation, so you will run into it often.
