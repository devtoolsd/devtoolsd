---
name: Wasmtime
slug: wasmtime
rank: 52
website: https://wasmtime.dev
description: Fast, secure standalone runtime for WebAssembly and WASI from the Bytecode Alliance, usable from the CLI or embedded in apps.
tool_type: runtime
pricing: free
open_source: true
license: Apache-2.0 WITH LLVM-exception
github: bytecodealliance/wasmtime
logo: https://github.com/bytecodealliance.png?size=96
docs_url: https://docs.wasmtime.dev
categories: [build-tools]

tags: [webassembly, wasi, rust, sandbox, components]
platforms: [windows, macos, linux]
languages: [rust]
language: rust
features:
  - Runs WebAssembly outside the browser
  - WASI support for files, sockets, and clocks
  - Component model for composing modules
  - Embeddable in Rust, C, Python, Go, and more
install: |
  curl https://wasmtime.dev/install.sh -sSf | bash
---

Wasmtime runs WebAssembly modules on servers, on the command line, or embedded in another program. WebAssembly code runs in a tight sandbox with capabilities granted explicitly through WASI, so you can execute untrusted plugins without handing them your whole machine.

The Bytecode Alliance, a nonprofit with members such as Mozilla and Fastly, develops it, and it is used by serverless platforms and plugin systems. Support for the component model aims to let modules written in different languages interoperate.

For everyday web development you will not touch it directly. It matters if you build plugin architectures, edge compute, or safe code execution, and increasingly for running agent-generated code with strong isolation.
