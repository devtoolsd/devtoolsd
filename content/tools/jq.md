---
name: jq
slug: jq
rank: 90
website: https://jqlang.org
description: Lightweight command-line processor for JSON that slices, filters, and transforms data with a compact query language.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: jqlang/jq
logo: https://github.com/jqlang.png?size=96
docs_url: https://jqlang.org/manual
categories: [cli-utilities]

tags: [json, cli, parsing, api, scripting]
platforms: [macos, linux, windows]
languages: [c]
language: c
features:
  - Filter and reshape JSON with a concise language
  - Pretty-prints and colorizes output
  - Works well in shell pipelines with curl
  - Single static binary
install: |
  brew install jq
---

JSON is everywhere, and jq is how you tame it on the command line. Pipe an API response into `jq '.items[] | {name, id}'` and you get exactly the fields you want. It also pretty-prints, which alone justifies the install.

The language supports conditionals, functions, and reducing, so it can do real data transformation, though the syntax takes practice. The manual is worth reading once.

For other formats, yq handles YAML and similar data, and Nushell and DuckDB offer alternatives for heavier analysis. jq remains the quick, universal tool you will use daily when working with APIs and cloud CLIs.
