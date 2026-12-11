---
name: LLDB
slug: lldb
rank: 50
website: https://lldb.llvm.org
description: LLVM's debugger, the default on macOS and iOS, with a scriptable Python API and strong support for Swift, Rust, and C++.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0 WITH LLVM-exception
github: llvm/llvm-project
logo: https://github.com/llvm.png?size=96
docs_url: https://lldb.llvm.org/use/tutorial.html
categories: [debugging, cli-utilities]
tags: [debugger, llvm, swift, rust, native]
platforms: [macos, linux, windows]
languages: [cpp]
language: cpp
features:
  - Breakpoints, expressions, and stack inspection
  - Python scripting and custom commands
  - Integrates with Xcode and VS Code
  - Works with Swift, Objective-C, C, C++, and Rust
install: |
  # included with Xcode command line tools, or install the LLVM package
---

LLDB is what Xcode uses under the hood, and it also debugs Rust and C++ programs on Linux. Its expression evaluator can run code in the context of a paused program, which is handy for poking at objects.

The commands differ from GDB, but cheat sheets map between them. For Rust, the VS Code CodeLLDB extension gives a graphical experience.
