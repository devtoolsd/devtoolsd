---
name: fd
slug: fd
rank: 80
website: https://github.com/sharkdp/fd
description: Simple, fast, and user-friendly alternative to find with sensible defaults and colored output.
tool_type: cli
pricing: free
open_source: true
license: MIT OR Apache-2.0
github: sharkdp/fd
docs_url: https://github.com/sharkdp/fd#readme
categories: [cli-utilities]

tags: [find, files, rust, search, productivity]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Regex or glob patterns with smart case
  - Ignores hidden files and .gitignore entries by default
  - Parallel directory traversal
  - Execute commands on results with -x
install: |
  brew install fd
---

fd makes finding files feel obvious. `fd config` lists every file whose name matches, recursively, with no flags to remember, while `find . -name '*config*'` needs a small ritual. It skips hidden and ignored files by default and uses all your cores.

You can run a command on each result with `-x`, for example converting images in parallel, and combine it with ripgrep and fzf for a quick file-opening workflow.

It does not replace `find` for exotic queries based on permissions or timestamps, though it covers most everyday use. Some systems install it under the name `fdfind` to avoid a name clash.
