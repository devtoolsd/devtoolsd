---
name: Testify
slug: testify
rank: 80
language: go
description: Go testing toolkit with assertions, mocks, and suites that make test code shorter and failures clearer.
logo: https://github.com/stretchr.png?size=96
website: https://github.com/stretchr/testify
github: stretchr/testify
year: 2012
pricing: free
open_source: true
license: MIT
library_type: testing
tags: [testing, go, assertions, mocks, suites]
frameworks: []
related_libraries: [cobra]
---

Go's standard `testing` package is intentionally minimal, so every error check turns into an if statement. Testify's `assert` and `require` packages replace that with calls like `assert.Equal(t, want, got)`, which print readable diffs when they fail. `require` stops the test on failure.

It also includes a mock package and test suites with setup and teardown.

Some Go developers prefer the standard library and table-driven tests with `cmp.Diff`. Testify is the most common helper, and you will find it in a large share of Go repositories. Keep tests focused, and avoid over-mocking.
