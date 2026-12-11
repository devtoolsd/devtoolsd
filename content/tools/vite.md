---
name: Vite
slug: vite
rank: 94
website: https://vite.dev
description: Fast front-end build tool with an instant dev server and optimized production builds, the default in most modern JavaScript frameworks.
tool_type: build
pricing: free
open_source: true
license: MIT
github: vitejs/vite
logo: https://github.com/vitejs.png?size=96
docs_url: https://vite.dev/guide
categories: [build-tools]

tags: [javascript, bundler, dev-server, hmr, esm, frontend]
platforms: [windows, macos, linux]
company: VoidZero
languages: [typescript]
language: typescript
features:
  - Dev server using native ES modules with instant hot reload
  - Production builds powered by Rollup, moving toward Rolldown
  - Plugin API shared with Rollup
  - Templates for React, Vue, Svelte, Solid, and others
  - Foundation for Vitest, SvelteKit, Astro, and Nuxt
install: |
  npm create vite@latest
---

Evan You created Vite to escape slow startup times in big webpack projects. Instead of bundling everything before the dev server starts, it serves source files over native ES modules and only transforms what the browser asks for, so startup takes a moment and hot updates are near instant. Production builds use Rollup.

Its plugin system is compatible with Rollup's, and it sits underneath many frameworks, including SvelteKit, Astro, Nuxt, and Remix, plus test runner Vitest. The State of JS survey shows it close to webpack in usage and far ahead in satisfaction.

VoidZero, the company founded by Evan You, is working on Rolldown and Oxc to replace parts of the pipeline with Rust. If you start a new front-end project without a meta-framework, Vite is where to begin.
