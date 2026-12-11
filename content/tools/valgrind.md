---
name: Valgrind
slug: valgrind
rank: 50
website: https://valgrind.org
description: Instrumentation framework whose Memcheck tool finds memory leaks, invalid reads and writes, and use of uninitialized values in native programs.
tool_type: cli
pricing: free
open_source: true
license: GPL-2.0
docs_url: https://valgrind.org/docs/manual
categories: [debugging, testing]
tags: [memory, leaks, c, cpp, profiling]
platforms: [linux, macos]
languages: [c]
language: c
features:
  - Memcheck detects memory errors and leaks
  - Callgrind and Cachegrind for profiling
  - Helgrind for data races
  - No recompilation required
install: |
  sudo apt install valgrind
---

Valgrind runs your program on a virtual CPU and watches every memory access. It reports where memory was freed twice or read before being written, which are the bugs behind many crashes and security holes.

Programs run many times slower under it. Compiler sanitizers such as AddressSanitizer are faster and often preferred, but Valgrind needs no rebuild and has tools for cache and call profiling.
