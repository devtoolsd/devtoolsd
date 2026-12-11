---
name: Bash
slug: bash
rank: 82
description: The GNU Bourne Again Shell, the default scripting language of Linux and macOS automation.
website: https://gnu.org/software/bash/
year: 1989
paradigm: [scripting, imperative]
typing: dynamic
compilation: interpreted
tags: [scripting, automation, linux, devops, shell, cli]
---

Bash is the lingua franca of Unix automation, cron jobs, deployment scripts, CI pipelines, and dotfiles are almost universally written in it. Despite quirky syntax, its ubiquity on every Linux server and macOS machine makes it an essential tool for every developer.

Bash is the default login shell on many Linux systems, and macOS ships an old version because of licensing, which is why portable scripts avoid newer features. Use `set -euo pipefail`, quote your variables, and run ShellCheck. When a script needs real data structures or error handling, switch to Python or Go instead of fighting the shell.
