---
name: Rollup
slug: rollup
rank: 64
website: https://rollupjs.org
description: JavaScript module bundler focused on ES modules and tree shaking, popular for building libraries.
tool_type: build
pricing: free
open_source: true
license: MIT
github: rollup/rollup
logo: https://github.com/rollup.png?size=96
docs_url: https://rollupjs.org/introduction
categories: [build-tools]

tags: [javascript, bundler, esm, tree-shaking, libraries]
platforms: [windows, macos, linux]
languages: [javascript]
language: javascript
features:
  - Pioneered tree shaking for ES modules
  - Outputs ESM, CommonJS, UMD, and more
  - Clean plugin API used by Vite
  - Small, readable output bundles
install: |
  npm install --save-dev rollup
---

Rollup popularized treating ES modules as the way to bundle JavaScript. Its tree shaking removes unused exports, and the output tends to be compact and readable, which is why library authors preferred it over webpack for years. It can produce ESM, CommonJS, and browser formats from the same source.

Vite uses it for production builds, and its plugin interface became a shared standard among several tools. Rolldown, a Rust port, is meant to replace it inside Vite.

For applications, you rarely configure it directly. For libraries, it remains a good choice, though tools like tsdown and unbuild offer simpler workflows on top of newer engines.
