---
name: hyperfine
slug: hyperfine
rank: 52
website: https://github.com/sharkdp/hyperfine
description: Command-line benchmarking tool that runs commands many times and reports statistics, with warmup and comparison support.
tool_type: cli
pricing: free
open_source: true
license: MIT OR Apache-2.0
github: sharkdp/hyperfine
docs_url: https://github.com/sharkdp/hyperfine#readme
categories: [cli-utilities, testing]

tags: [benchmark, performance, cli, rust]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Multiple runs with mean, min, max, and standard deviation
  - Warmup runs and cache clearing
  - Compare several commands side by side
  - Export to JSON, CSV, and Markdown
install: |
  brew install hyperfine
---

hyperfine answers the question of whether your change made a command faster. Give it two commands, such as `hyperfine 'fd . -e js' 'find . -name "*.js"'`, and it runs each many times, handles warmup, and reports the mean, spread, and which is faster by what factor.

It detects statistical outliers and warns when the first run was slow because of a cold cache, which is a common source of misleading numbers.

It benchmarks whole programs and is not a replacement for microbenchmark libraries inside a language. It is useful for comparing CLI tools, build commands, and scripts, and for including numbers in a pull request.
