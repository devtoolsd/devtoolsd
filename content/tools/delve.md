---
name: Delve
slug: delve
rank: 40
website: https://github.com/go-delve/delve
description: Debugger for the Go language that understands goroutines, channels, and Go's runtime, used by VS Code and GoLand.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: go-delve/delve
logo: https://github.com/go-delve.png?size=96
docs_url: https://github.com/go-delve/delve/tree/master/Documentation
categories: [debugging, cli-utilities]
tags: [debugger, go, goroutines, cli, editor-integration]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Breakpoints with goroutine awareness
  - Evaluate expressions and call functions
  - Headless mode for editor integration
  - Attach to running processes
install: |
  go install github.com/go-delve/delve/cmd/dlv@latest
---

General-purpose debuggers struggle with goroutines and Go's data structures. Delve was built for the language and shows each goroutine's stack, inspects channels and maps, and lets you step through concurrent code.

Most people use it through an editor, which launches `dlv` in headless mode. For production issues, combine it with pprof and logs.
