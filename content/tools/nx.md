---
name: Nx
slug: nx
rank: 74
website: https://nx.dev
description: Monorepo build system with computation caching, affected-only commands, code generators, and a plugin ecosystem.
tool_type: build
pricing: freemium
open_source: true
license: MIT
github: nrwl/nx
logo: https://github.com/nrwl.png?size=96
docs_url: https://nx.dev/docs
categories: [build-tools]

tags: [monorepo, caching, generators, javascript, workspace]
platforms: [windows, macos, linux]
company: Nx
languages: [typescript, rust]
language: typescript
features:
  - Caches task results locally and remotely
  - Runs only tasks affected by your changes
  - Project graph visualization
  - Generators and plugins for many frameworks
  - Nx Cloud for distributed task execution
install: |
  npx create-nx-workspace@latest
---

Nx figures out which projects a commit affects and runs builds and tests only for those, with caching on top. Its project graph shows how packages depend on each other, and generators scaffold new libraries and applications that follow your repo's conventions.

It supports JavaScript and TypeScript first, with plugins for Angular, React, Node, and increasingly other languages. Nx Cloud, a paid service, adds remote caching and distributed task execution across machines, and its team has also built features for AI-assisted development.

It has more concepts than Turborepo, and some teams find the plugin system heavy. For large organizations with many apps in one repository, the structure and tooling pay off.
