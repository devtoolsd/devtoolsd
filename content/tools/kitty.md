---
name: kitty
slug: kitty
rank: 60
website: https://sw.kovidgoyal.net/kitty
description: Fast, GPU-based terminal with a graphics protocol, tabs, layouts, and a scriptable extension system called kittens.
tool_type: cli
pricing: free
open_source: true
license: GPL-3.0
github: kovidgoyal/kitty
docs_url: https://sw.kovidgoyal.net/kitty
categories: [terminals]

tags: [terminal, gpu, graphics, python, layouts]
platforms: [macos, linux]
languages: [python, c]
language: c
features:
  - Windows, tabs, and flexible layouts without tmux
  - Kitty graphics protocol for images in the terminal
  - Kittens, small scripts for diffing, SSH, and more
  - Remote control from the command line
install: |
  brew install --cask kitty
---

Kitty is a terminal with ambition. It renders on the GPU, supports tabs and window layouts natively, and introduced a graphics protocol that other tools, including image viewers and file managers, now use to draw images inline. Kittens add features like a side-by-side diff and an enhanced SSH command.

You can script it with remote control commands, which suits power users who automate their environment.

Its configuration and keyboard model take some learning, and the creator is known for strong opinions about design choices. If you want a capable terminal with integrated multiplexing, it is a good alternative to iTerm2 and tmux together.
