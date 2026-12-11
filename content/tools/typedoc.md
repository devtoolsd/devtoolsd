---
name: TypeDoc
slug: typedoc
rank: 40
website: https://typedoc.org
description: Documentation generator for TypeScript projects that reads your types and TSDoc comments to produce API reference sites.
tool_type: build
pricing: free
open_source: true
license: Apache-2.0
github: TypeStrong/typedoc
logo: https://github.com/TypeStrong.png?size=96
docs_url: https://typedoc.org/documents/Overview.html
categories: [documentation, build-tools]
tags: [typescript, docs, api-reference, tsdoc, markdown]
platforms: [linux, macos, windows]
languages: [typescript]
language: typescript
features:
  - Builds HTML or JSON from TypeScript sources
  - Understands TSDoc and JSDoc comments
  - Plugins for Markdown and other outputs
  - Links to source on GitHub
install: |
  npm install --save-dev typedoc
---

TypeDoc turns exported types, functions, and classes into a browsable reference. Because it uses the TypeScript compiler, signatures are accurate without duplicating them in comments.

Libraries often publish the generated site on GitHub Pages. A good reference needs good comments, so write short descriptions and examples in your source.
