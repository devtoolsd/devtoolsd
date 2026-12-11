---
name: Yarn
slug: yarn
rank: 62
website: https://yarnpkg.com
description: JavaScript package manager from Facebook, with the modern Berry versions offering Plug'n'Play and zero-install workflows.
tool_type: build
pricing: free
open_source: true
license: BSD-2-Clause
github: yarnpkg/berry
logo: https://github.com/yarnpkg.png?size=96
docs_url: https://yarnpkg.com/getting-started
categories: [package-managers]

tags: [javascript, packages, workspaces, pnp, monorepo]
platforms: [windows, macos, linux]
languages: [typescript]
language: typescript
features:
  - Deterministic installs with yarn.lock
  - Plug'n'Play removes the node_modules folder
  - Workspaces and constraints for monorepos
  - Plugin system
install: |
  corepack enable
  yarn init -2
---

Yarn launched in 2016 as a faster, more reliable alternative to the npm of that time, and it pushed npm to adopt lockfiles and speed improvements. The classic version 1 is still all over older projects, while "Yarn Berry," version 2 and later, was a rewrite with a plugin architecture.

Berry's headline feature is Plug'n'Play, which skips the `node_modules` folder and resolves modules from a cache file. It can make installs instant and allows committing dependencies to Git, though some tools require compatibility patches.

Many teams stayed on Yarn 1 or moved to pnpm instead. Yarn still has a loyal following, particularly in large monorepos that benefit from its constraints and plugins. If you inherit a project, check which major version it uses.
