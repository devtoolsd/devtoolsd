---
name: zerolog
slug: zerolog
rank: 48
language: go
description: Zero-allocation JSON logger for Go with a fluent API, designed for speed and structured output.
website: https://github.com/rs/zerolog
github: rs/zerolog
year: 2017
pricing: free
open_source: true
license: MIT
library_type: logging
tags: [logging, json, structured, performance, go]
frameworks: [gin, echo]
related_libraries: [zap]
---

zerolog's chain-style API writes JSON without allocating memory, making it very fast. Contextual loggers carry fields from request handlers through function calls.

The standard `log/slog` package now covers structured logging, which reduces the need for third-party loggers in new code. Choose zerolog if its performance or API suits you.
