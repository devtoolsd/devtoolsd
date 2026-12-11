---
name: Parcel
slug: parcel
rank: 42
website: https://parceljs.org
description: Zero-configuration web bundler that detects what your project needs and builds it, with a Rust core.
tool_type: build
pricing: free
open_source: true
license: MIT
github: parcel-bundler/parcel
logo: https://github.com/parcel-bundler.png?size=96
docs_url: https://parceljs.org/docs
categories: [build-tools]

tags: [javascript, bundler, zero-config, rust, css]
platforms: [windows, macos, linux]
languages: [javascript, rust]
language: javascript
features:
  - Works with no config file for common setups
  - Handles HTML, CSS, JavaScript, images, and more
  - Multi-core compilation with caching
  - Built-in dev server and hot reload
install: |
  npm install --save-dev parcel
---

Parcel's pitch is simplicity. Point it at an HTML file and it finds the scripts and styles, installs transformers it needs, and builds an optimized bundle with a dev server and hot reload included. Beginners can get a working app without touching a config file.

Under the hood it uses a Rust core and SWC for speed, and it supports features like image optimization, code splitting, and CSS modules.

It has lost mindshare to Vite, and the ecosystem of plugins is smaller. It is still a good option for quick projects and for teams that dislike writing bundler configuration.
