---
name: pnpm
slug: pnpm
rank: 84
website: https://pnpm.io
description: Fast, disk-efficient JavaScript package manager that stores each dependency once and links it into projects.
tool_type: build
pricing: free
open_source: true
license: MIT
github: pnpm/pnpm
logo: https://github.com/pnpm.png?size=96
docs_url: https://pnpm.io/motivation
categories: [package-managers]

tags: [javascript, packages, monorepo, workspaces, node-modules]
platforms: [windows, macos, linux]
languages: [typescript]
language: typescript
features:
  - Content-addressable global store with hard links
  - Strict node_modules layout that blocks phantom dependencies
  - First-class workspace support for monorepos
  - Catalogs and overrides for consistent versions
install: |
  corepack enable pnpm
  # or
  npm install -g pnpm
---

pnpm solves two npm annoyances at once. It saves every package version once in a global store and hard-links it into each project, which saves a lot of disk space and speeds up installs. And its `node_modules` layout is strict, so your code can only import what it declared, which catches bugs that flat layouts hide.

Workspaces are a particular strength, making it the usual choice for monorepos alongside Turborepo or Nx. Settings like catalogs let a monorepo share dependency versions from one place.

The strictness occasionally breaks packages that rely on undeclared imports, though the fix is usually a one-line config. Most developers who switch do not return to npm.
