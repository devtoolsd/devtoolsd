---
name: LLVM
slug: llvm
rank: 76
website: https://llvm.org
description: Collection of modular compiler and toolchain technologies, the basis of Clang, Rust, Swift, and many other compilers.
tool_type: build
pricing: free
open_source: true
license: Apache-2.0 WITH LLVM-exception
github: llvm/llvm-project
logo: https://github.com/llvm.png?size=96
docs_url: https://llvm.org/docs
categories: [build-tools]
tags: [compiler, clang, ir, optimization, backend]
platforms: [linux, macos, windows]
languages: [cpp]
language: cpp
features:
  - Portable intermediate representation and optimizer
  - Backends for x86, ARM, RISC-V, WebAssembly, and GPUs
  - Clang C and C++ compiler
  - Tools such as LLD and LLDB
install: |
  brew install llvm
---

LLVM started as a research project at the University of Illinois and became the shared engine behind many languages. Front ends such as Clang, rustc, and Swift emit LLVM IR, and the optimizer and code generators handle the rest, so new languages can reach many platforms cheaply.

If you compile C++ on a Mac, you are using it, and so is any Rust or Swift developer. Compiler engineers learn its IR, while everyone else benefits from faster builds, sanitizers, and tools like clang-format and clangd.
