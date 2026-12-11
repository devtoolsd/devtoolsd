---
name: Chai
slug: chai
rank: 50
language: javascript
description: Assertion library for Node and browsers that offers expect, should, and assert styles, commonly paired with Mocha.
logo: https://github.com/chaijs.png?size=96
website: https://www.chaijs.com
github: chaijs/chai
year: 2011
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [testing, assertions, bdd, tdd, javascript]
related_frameworks: [mocha, jest, vitest]
features:
  - "Readable chains such as expect(x).to.equal(3)"
  - "Plugins for promises, DOM, HTTP, and more"
  - "Works with any test runner"
install:
  npm: "npm install -D chai"
---

Chai provides the assertions in a test: `expect(result).to.deep.equal({ ok: true })`. It supports BDD-style `expect` and `should` chains and the more traditional `assert`, and plugins add helpers for promises, HTTP responses, and more.

It grew up alongside Mocha, which has no assertion library of its own, and the pair was standard in Node for years.

Jest and Vitest include their own `expect`, so new projects rarely need Chai separately. It lives on in existing Mocha suites and in codebases that like its expressive chains. It is stable and still maintained.
