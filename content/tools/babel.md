---
name: Babel
slug: babel
rank: 68
website: https://babeljs.io
description: Pluggable JavaScript compiler that transforms newer syntax, JSX, and TypeScript into code that runs in older environments.
tool_type: build
pricing: free
open_source: true
license: MIT
github: babel/babel
logo: https://github.com/babel.png?size=96
docs_url: https://babeljs.io/docs
categories: [build-tools]

tags: [javascript, compiler, transpiler, jsx, plugins]
platforms: [windows, macos, linux]
languages: [javascript]
language: javascript
features:
  - Transforms modern JavaScript syntax
  - Presets for React, TypeScript, and env targeting
  - Plugin API for custom transforms
  - Used by many tools such as React Native and Jest
install: |
  npm install --save-dev @babel/core @babel/preset-env
---

Babel made it possible to use new JavaScript features years before browsers supported them. It parses code into an AST, applies plugins, and emits older syntax, and its presets bundled the common choices, like turning JSX into function calls. It shaped how the language evolved by letting proposals be tried in real projects.

Today browsers support most modern syntax, and faster compilers like SWC and esbuild handle everyday transforms. Babel survives in React Native, in tools that need specific plugins, and where custom AST transforms are required.

If you are starting a new project, you likely do not need to configure it directly. Learning how it works remains useful for understanding the tooling behind your framework.
