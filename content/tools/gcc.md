---
name: GCC
slug: gcc
rank: 74
website: https://gcc.gnu.org
description: The GNU Compiler Collection, a free compiler for C, C++, Fortran, Go, and other languages that has shaped open-source software since 1987.
tool_type: build
pricing: free
open_source: true
license: GPL-3.0-or-later
docs_url: https://gcc.gnu.org/onlinedocs
categories: [build-tools]
tags: [compiler, c, cpp, gnu, linux]
platforms: [linux, macos, windows]
company: GNU Project
languages: [c]
language: c
features:
  - Compilers for C, C++, Fortran, Ada, and more
  - Wide architecture support
  - Optimization and sanitizer options
  - The default compiler on most Linux distributions
install: |
  sudo apt install build-essential
---

GCC compiles the Linux kernel and much of the software that runs on it. Richard Stallman started it as the compiler for the GNU system, and it supports an enormous range of processors, including embedded ones.

Clang and GCC compete in diagnostics and optimization, and projects often test with both. Learning common flags such as `-O2`, `-Wall`, and `-fsanitize=address` gives you a lot of power.
