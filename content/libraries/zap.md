---
name: zap
slug: zap
rank: 64
language: go
description: Blazing fast, structured, leveled logging library for Go from Uber, designed to minimize allocations.
logo: https://github.com/uber-go.png?size=96
website: https://pkg.go.dev/go.uber.org/zap
github: uber-go/zap
year: 2016
pricing: free
open_source: true
license: MIT
library_type: logging
tags: [logging, go, structured, performance, uber]
frameworks: [gin, echo]
related_libraries: [viper]
---

zap logs structured fields with almost no allocation, which matters in services that log heavily. It provides a typed, fast `Logger` and a friendlier `SugaredLogger`, outputs JSON in production, and a console format for development.

Go 1.21 introduced `log/slog` in the standard library, which covers structured logging with no dependency and is gaining ground. Many existing services still use zap, and you can use it as an slog backend.

For new code, evaluate slog first. Choose zap when you need its performance characteristics or already depend on it in your stack.
