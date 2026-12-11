---
name: Jasmine
slug: jasmine
rank: 34
language: javascript
description: Behavior-driven development testing framework for JavaScript with a readable syntax, built-in assertions, and no dependency on browsers or DOM.
logo: https://github.com/jasmine.png?size=96
website: https://jasmine.github.io
github: jasmine/jasmine
year: 2008
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [testing, bdd, javascript, nodejs, browser]
related_frameworks: [jest, mocha, vitest]
features:
  - "describe, it, and expect syntax"
  - "Spies for mocking"
  - "Runs in Node and browsers"
  - "No external dependencies"
install:
  npm: "npm install --save-dev jasmine"
---

Jasmine popularized the `describe` and `it` style that Jest and Mocha share. It bundles assertions and spies, so you need no additional libraries.

Angular's older tooling used it with Karma. Newer projects pick Jest or Vitest, though Jasmine remains maintained and convenient for simple suites.
