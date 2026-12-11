---
name: Rspack
slug: rspack
rank: 58
website: https://rspack.rs
description: Rust-based bundler from ByteDance designed as a faster, mostly compatible replacement for webpack.
tool_type: build
pricing: free
open_source: true
license: MIT
github: web-infra-dev/rspack
logo: https://github.com/web-infra-dev.png?size=96
docs_url: https://rspack.rs/guide/start/introduction
categories: [build-tools]

tags: [rust, bundler, webpack-compatible, module-federation, bytedance]
platforms: [windows, macos, linux]
company: ByteDance
languages: [rust]
language: rust
features:
  - Compatible with the webpack plugin and loader ecosystem
  - Built-in SWC transforms and CSS handling
  - Module Federation support
  - Often an order of magnitude faster builds than webpack
install: |
  npm create rspack@latest
---

Rspack answers the question of what to do with a giant webpack setup that takes minutes to build. It reimplements webpack's architecture in Rust and keeps compatibility with most loaders and plugins, so many projects can migrate by changing a few lines of config and see large speedups.

It was created at ByteDance for their enormous internal applications, then open-sourced. Its sibling tools, such as Rsbuild, provide a friendlier configuration layer for new projects.

It is less appealing if you are starting fresh, where Vite is the common pick. For teams locked into webpack features like Module Federation, it is a pragmatic upgrade path.
