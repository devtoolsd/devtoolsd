---
name: Cobra
slug: cobra
rank: 80
language: go
description: Library for building powerful CLI applications in Go, used by kubectl, Hugo, GitHub CLI, and most major Go tools.
website: https://cobra.dev
github: spf13/cobra
year: 2013
pricing: free
open_source: true
license: Apache-2.0
library_type: cli
tags: [cli, commands, flags, shell-completion, go, devtools]
related_libraries: [viper]
---

Cobra provides a POSIX-compliant flag system, nested subcommands, shell autocompletion for bash/zsh/fish/PowerShell, and automatic help generation. The `cobra-cli` generator scaffolds new commands. It pairs with Viper for configuration management, the combination powers kubectl, Hugo, and the GitHub CLI.

Cobra powers a long list of well-known tools, including kubectl, Hugo, and the GitHub CLI, which means a developer who learns it can read most Go command-line code. It pairs with Viper for configuration through files and environment variables. The structure is a little verbose for tiny tools, where the standard library's flag package may be enough.
