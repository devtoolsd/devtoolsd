---
name: Node.js
slug: nodejs
rank: 97
website: https://nodejs.org
description: Cross-platform JavaScript runtime built on V8, used for servers, tooling, and scripts.
tool_type: runtime
pricing: free
open_source: true
license: MIT
github: nodejs/node
logo: https://github.com/nodejs.png?size=96
docs_url: https://nodejs.org/docs/latest/api
categories: [build-tools]

tags: [javascript, v8, server, npm, event-loop]
platforms: [windows, macos, linux]
languages: [javascript, cpp]
language: javascript
features:
  - V8 engine with an event-driven, non-blocking I/O model
  - npm bundled for installing packages
  - Built-in test runner, watch mode, and fetch
  - Recent versions can run TypeScript files by stripping types
  - Long-term support releases on a predictable schedule
install: |
  brew install node
  # or use a version manager such as nvm or mise
---

Ryan Dahl released Node.js in 2009, taking Chrome's V8 engine out of the browser and wrapping it with an event loop and file and network APIs. The idea that one language could run on both the client and the server reshaped web development, and the whole npm ecosystem grew out of it.

Today it is maintained under the OpenJS Foundation, with even-numbered versions entering long-term support. Features that once needed packages are now built in, including a test runner, a watch mode, the fetch API, and a way to run TypeScript files directly by stripping their types.

Alternatives have appeared in Deno and Bun, both faster in places, but Node's compatibility and ecosystem keep it the default. Pin your Node version in a `.nvmrc` or `mise.toml` file, and use an LTS release for production.
