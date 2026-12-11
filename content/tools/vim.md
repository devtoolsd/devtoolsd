---
name: Vim
slug: vim
rank: 76
website: https://www.vim.org
description: Modal text editor that dates from the 1990s and remains a staple of terminals, servers, and editor keybindings everywhere.
tool_type: editor
pricing: free
open_source: true
license: Vim
github: vim/vim
logo: https://github.com/vim.png?size=96
docs_url: https://vimhelp.org
categories: [editors-ides]

tags: [vim, modal, terminal, editor, vimscript]
platforms: [windows, macos, linux]
languages: [c]
language: c
features:
  - Modal editing with composable commands
  - Runs in any terminal, including over SSH
  - Vim9 script and a plugin ecosystem
  - Built-in help system
install: |
  brew install vim
---

Vim's modal design separates typing text from commanding the editor. In normal mode, short commands compose: `d2w` deletes two words, `ci"` changes the text inside quotes. Once those habits sink in, editing becomes a fast, keyboard-only language, and the same keys now work in nearly every other editor through Vim mode extensions.

It is installed on almost every server, so knowing the basics saves you when you SSH into a box with nothing else. Bram Moolenaar created and led it until his death in 2023, and a community now maintains it.

Neovim forked it with a more modern architecture and Lua scripting, and attracts most of the plugin development today. Vim itself is stable and conservative, and for many that is the appeal. Learn `vimtutor` in your first week.
