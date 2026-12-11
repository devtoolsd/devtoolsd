---
name: tsx
slug: tsx
rank: 58
website: https://tsx.is
description: Runs TypeScript and ESM files directly in Node.js with a single command, powered by esbuild.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: privatenumber/tsx
docs_url: https://tsx.is
categories: [build-tools]

tags: [typescript, node, esbuild, scripts, watch]
platforms: [windows, macos, linux]
languages: [typescript]
language: typescript
features:
  - npx tsx script.ts runs TypeScript without compiling
  - Watch mode for rapid iteration
  - Works with ESM and CommonJS
  - Respects tsconfig paths
install: |
  npm install --save-dev tsx
---

tsx is a drop-in replacement for `node` that understands TypeScript. Run `tsx script.ts` and it compiles on the fly with esbuild, handling ESM, CommonJS, and tsconfig path aliases. It is the quickest way to run a one-off TypeScript script or a dev server with watch mode.

It does not type-check, so run `tsc --noEmit` separately in CI or your editor. Node's own type-stripping support in newer versions covers the simplest cases, but tsx still handles more syntax and configurations.

For small tools, scripts, and development servers, it removes the need for a build step. Production code is usually compiled ahead of time.
