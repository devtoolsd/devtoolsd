---
name: AVA
slug: ava
rank: 30
language: javascript
description: Minimal Node.js test runner that runs tests concurrently in separate processes, with a clean output and async support.
logo: https://github.com/avajs.png?size=96
website: https://github.com/avajs/ava
github: avajs/ava
year: 2015
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [testing, nodejs, concurrent, async, esm]
related_frameworks: [jest, mocha, vitest]
features:
  - "Each test file runs in its own process"
  - "Promises and async functions supported natively"
  - "Power assert style failure messages"
  - "Snapshot testing"
install:
  npm: "npm install --save-dev ava"
---

AVA took a strict stance that tests should be isolated and concurrent, so one test cannot affect another. That catches hidden dependencies and makes suites fast on multicore machines.

Node now has a built-in test runner, which covers a lot of the same ground. AVA remains a thoughtful option for library authors.
