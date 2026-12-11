---
name: Deno
slug: deno
rank: 70
website: https://deno.com
description: Secure-by-default JavaScript and TypeScript runtime from Node's creator, with built-in tooling and npm compatibility.
tool_type: runtime
pricing: freemium
open_source: true
license: MIT
github: denoland/deno
logo: https://github.com/denoland.png?size=96
docs_url: https://docs.deno.com
categories: [build-tools]

tags: [javascript, typescript, runtime, rust, permissions, jsr]
platforms: [windows, macos, linux]
company: Deno Land
languages: [rust, typescript]
language: typescript
features:
  - Runs TypeScript with no configuration
  - Permission flags control file, network, and environment access
  - Built-in formatter, linter, test runner, and bundler
  - Imports npm packages and JSR registry modules
  - Deno Deploy for edge hosting
install: |
  brew install deno
---

Ryan Dahl started Deno to fix design decisions he regretted in Node. Programs run in a sandbox, so a script has no access to the file system or network unless you pass flags such as `--allow-read`. TypeScript works out of the box, and the formatter, linter, and test runner ship in the single binary.

Early on it avoided npm, which hurt adoption. Since version 2 it supports npm packages and most Node APIs, so migration is realistic for many projects. The team also runs JSR, a TypeScript-first package registry, and Deno Deploy for edge hosting.

It has not displaced Node, and framework support for some tools lags. It is excellent for scripts, small services, and anyone who values the security model. The permission system alone is a reason to try it on untrusted code.
