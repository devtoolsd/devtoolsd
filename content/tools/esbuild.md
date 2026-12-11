---
name: esbuild
slug: esbuild
rank: 80
website: https://esbuild.github.io
description: Extremely fast JavaScript and TypeScript bundler and minifier written in Go.
tool_type: build
pricing: free
open_source: true
license: MIT
github: evanw/esbuild
docs_url: https://esbuild.github.io/getting-started
categories: [build-tools]

tags: [javascript, typescript, bundler, minifier, go]
platforms: [windows, macos, linux]
languages: [go]
language: go
features:
  - Bundles and minifies in milliseconds
  - Handles TypeScript, JSX, and CSS
  - Simple CLI and JavaScript API
  - Used inside Vite, tsx, and many other tools
install: |
  npm install --save-exact --save-dev esbuild
---

Evan Wallace wrote esbuild in Go to prove that JavaScript tooling did not have to be slow, and it is ten to a hundred times faster than the tools it was compared against. It bundles, minifies, and converts TypeScript and JSX, usually in a fraction of a second.

It deliberately does less than webpack. It does not type-check, offers a smaller plugin API, and some advanced code-splitting scenarios are limited. Many tools use it under the hood, including Vite's dependency pre-bundling and tsx.

For libraries, scripts, and simple apps, calling esbuild directly works well. For full applications, a framework or Vite gives you the extras on top.
