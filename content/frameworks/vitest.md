---
name: Vitest
slug: vitest
rank: 90
language: typescript
description: Vite-native test runner with a Jest-compatible API, instant watch mode, and first-class TypeScript and ESM support.
logo: https://github.com/vitest-dev.png?size=96
website: https://vitest.dev
github: vitest-dev/vitest
year: 2021
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [testing, unit-tests, vite, typescript, jest-compatible]
related_frameworks: [jest, playwright, mocha]
features:
  - "Reuses your Vite config, so tests see the same transforms as the app"
  - "Jest-compatible expect, mocks, and snapshots"
  - "Fast watch mode with smart re-runs"
  - "Browser mode and type testing"
install:
  npm: "npm install -D vitest"
---

Vitest runs your tests through Vite, so TypeScript, JSX, path aliases, and ESM work without extra configuration. If you already have a `vite.config.ts`, tests pick it up. The API mirrors Jest, which makes migration mostly a matter of changing imports and a few mocks.

Watch mode is its best daily feature: it re-runs only affected tests almost instantly. Newer versions added a browser mode that runs component tests in real browsers, and in-source testing.

It has become the default test runner for new Vite, Vue, Svelte, and many React projects. Jest remains dominant in older codebases and React Native, where its ecosystem is deeper. If you start fresh on Vite, choose Vitest.
