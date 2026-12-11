---
name: pprof
slug: pprof
rank: 44
website: https://github.com/google/pprof
description: Profiling visualization tool from Google that analyzes CPU and memory profiles, with flame graphs, call graphs, and a web interface.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0
github: google/pprof
logo: https://github.com/google.png?size=96
docs_url: https://github.com/google/pprof#readme
categories: [debugging, monitoring]
tags: [profiling, go, flamegraph, performance, cpu]
platforms: [linux, macos, windows]
company: Google
languages: [go]
language: go
features:
  - Interactive web UI with flame graphs
  - Reads Go, C++, and Java profile formats
  - Diffs profiles between runs
  - Integrates with Go's net/http/pprof endpoint
install: |
  go install github.com/google/pprof@latest
---

In Go, you import a profiling handler, hit an endpoint, and pprof turns the samples into a flame graph showing where time or memory goes. The format has been adopted by many other tools, including continuous profiling products.

Reading flame graphs takes a little practice but quickly pays off when tracking down slow code. Profile real workloads, not microbenchmarks, and always compare before and after a change.
