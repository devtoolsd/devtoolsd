---
name: ShellCheck
slug: shellcheck
rank: 62
website: https://www.shellcheck.net
description: Static analysis tool for shell scripts that spots quoting mistakes, portability problems, and common pitfalls in sh, Bash, and similar shells.
tool_type: cli
pricing: free
open_source: true
license: GPL-3.0
github: koalaman/shellcheck
docs_url: https://github.com/koalaman/shellcheck/wiki
categories: [code-quality, cli-utilities]
tags: [shell, bash, linter, static-analysis, haskell]
platforms: [linux, macos, windows]
languages: [haskell]
language: haskell
features:
  - Detects unquoted variables and word splitting bugs
  - Explains each warning in a public wiki
  - Editor and CI integrations
  - Supports sh, bash, dash, and ksh
install: |
  brew install shellcheck
---

Shell scripts fail in surprising ways, and ShellCheck catches many of them before they run. It warns that `$var` should be quoted, that `[ ]` behaves differently in POSIX sh, or that your loop reads a file incorrectly. Each warning has a wiki page with explanation and a fix.

Run it in your editor and CI for every script. It does not remove the limits of shell as a language, but it makes scripts much safer.
