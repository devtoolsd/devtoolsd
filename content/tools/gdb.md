---
name: GDB
slug: gdb
rank: 62
website: https://www.sourceware.org/gdb
description: The GNU Debugger for C, C++, and other native languages, supporting breakpoints, stack inspection, and remote debugging.
tool_type: cli
pricing: free
open_source: true
license: GPL-3.0
docs_url: https://sourceware.org/gdb/documentation
categories: [debugging, cli-utilities]
tags: [debugger, c, cpp, native, gnu]
platforms: [linux, macos, windows]
company: GNU Project
languages: [c]
language: c
features:
  - Breakpoints, watchpoints, and stepping
  - Inspect memory, registers, and threads
  - Core dump analysis and remote targets
  - Scriptable in Python
install: |
  sudo apt install gdb
---

GDB is the classic debugger for Unix. Run your program under it, break at a function, and inspect variables and the call stack, or load a core dump after a crash to see what went wrong.

Its command line is terse, and front ends like VS Code and `gdb -tui` make it friendlier. On macOS, LLDB is the default. Compile with debug symbols and learn a few core commands to get most of the benefit.
