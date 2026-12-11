---
name: Nushell
slug: nushell
rank: 54
website: https://www.nushell.sh
description: Modern shell that treats command output as structured tables, pipelines data like a dataframe, and is written in Rust.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: nushell/nushell
logo: https://github.com/nushell.png?size=96
docs_url: https://www.nushell.sh/book
categories: [shells]

tags: [shell, structured-data, rust, pipelines, cross-platform]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Commands output tables, lists, and records, not plain text
  - Built-in filters like where, select, and sort-by
  - Reads JSON, YAML, CSV, and SQLite natively
  - Consistent across Windows, macOS, and Linux
install: |
  brew install nushell
---

Nushell replaces the "everything is text" assumption with structured data. `ls` returns a table you can filter with `where size > 1mb | sort-by modified`, and `open data.json` gives you a record you can query without jq. Pipelines feel closer to working with a dataframe than parsing strings with grep and awk.

It runs on every major platform with the same behavior, which is a plus for Windows users.

The cost is compatibility. Bash scripts do not run, many tools assume POSIX behavior, and the language is still evolving. Most people use it as a data-wrangling shell or as a daily driver by choice. It is a fresh take worth trying if you often munge JSON or CSV.
