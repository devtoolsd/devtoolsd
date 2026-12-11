---
name: webpack
slug: webpack
rank: 76
website: https://webpack.js.org
description: Highly configurable module bundler that powered most of the JavaScript web for a decade and remains widely deployed.
tool_type: build
pricing: free
open_source: true
license: MIT
github: webpack/webpack
logo: https://github.com/webpack.png?size=96
docs_url: https://webpack.js.org/concepts
categories: [build-tools]

tags: [javascript, bundler, loaders, code-splitting, module-federation]
platforms: [windows, macos, linux]
languages: [javascript]
language: javascript
features:
  - Loaders handle CSS, images, and TypeScript
  - Code splitting and tree shaking
  - Module Federation for micro-frontends
  - Huge plugin ecosystem
install: |
  npm install --save-dev webpack webpack-cli
---

webpack taught the industry what a bundler could do: turn a graph of modules, styles, and images into optimized files for the browser. Its loaders and plugins can transform nearly anything, and features such as code splitting and Module Federation enabled architectures that nothing else offered at the time.

State of JS 2025 still found it among the most-used build tools, because countless production applications and frameworks depend on it. The cost is configuration complexity and slow builds compared to newer tools.

Most new projects choose Vite, Rspack, or a framework's built-in toolchain. Rspack deliberately mimics webpack's API, which gives older projects an easier migration path. If you maintain a webpack project, learning its internals is still useful.
