---
name: WebAssembly
slug: webassembly
rank: 70
description: Portable binary instruction format that runs near-native-speed code in browsers, servers, and edge runtimes, compiled from languages like Rust and C++.
website: https://webassembly.org
github: WebAssembly/spec
year: 2017
paradigm: [low-level, stack-machine]
typing: static
compilation: compiled
featured: false
tags: [wasm, web, runtime, portable, sandbox]
---

WebAssembly, or Wasm, is a compact binary format that browsers can execute at close to native speed. You do not usually write it by hand. Instead, you compile Rust, C, C++, Go, or other languages to it and load the module from JavaScript, which is how tools like Figma, Google Earth, and SQLite in the browser run heavy code on the web.

Outside the browser it has become a portable, sandboxed way to run code. Runtimes like Wasmtime and WasmEdge execute modules with only the capabilities you grant through WASI, which makes Wasm appealing for plugins, edge functions, and running untrusted or agent-generated code safely.

It is not a replacement for JavaScript. Interacting with the DOM still goes through JS glue, and debugging is rougher than for ordinary code. The component model, still being developed, aims to let modules written in different languages call each other cleanly. Watch it if you build platforms and plugin systems.
