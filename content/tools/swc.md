---
name: SWC
slug: swc
rank: 66
website: https://swc.rs
description: Rust-based compiler for JavaScript and TypeScript, used by Next.js, Parcel, and Deno as a faster alternative to Babel.
tool_type: build
pricing: free
open_source: true
license: Apache-2.0
github: swc-project/swc
logo: https://github.com/swc-project.png?size=96
docs_url: https://swc.rs/docs/getting-started
categories: [build-tools]

tags: [rust, compiler, typescript, jsx, babel-alternative]
platforms: [windows, macos, linux]
languages: [rust]
language: rust
features:
  - Transpiles modern JavaScript, TypeScript, and JSX
  - Minifier and bundler included
  - Plugin system through WebAssembly
  - Embedded in Next.js, Parcel, and others
install: |
  npm install --save-dev @swc/core @swc/cli
---

SWC stands for Speedy Web Compiler. It does what Babel does, converting modern syntax and TypeScript into code browsers and Node can run, but in Rust with parallelism, making it dozens of times faster. Many developers use it without noticing because Next.js and several test runners include it.

You can call it directly as a library or CLI, for example to compile a library or speed up Jest with `@swc/jest`.

Its plugin ecosystem is smaller than Babel's, and Wasm plugins are sensitive to version mismatches. If you rely on obscure Babel plugins, you may not be able to switch. Otherwise, it is a straightforward performance win.
