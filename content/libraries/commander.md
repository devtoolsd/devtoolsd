---
name: Commander.js
slug: commander
rank: 72
language: javascript
description: Complete solution for building Node.js command-line interfaces, with options, subcommands, and automatic help.
website: https://github.com/tj/commander.js
github: tj/commander.js
year: 2011
pricing: free
open_source: true
license: MIT
library_type: cli
tags: [cli, nodejs, arguments, subcommands, help]
frameworks: []
related_libraries: [chalk]
---

Commander is the long-running default for Node CLIs. You declare options and commands, attach actions, and call `parse`, and it generates help text, validates arguments, and handles subcommands like `git`. The API is small and has stayed stable for years.

TypeScript definitions are included, and it has no dependencies. Many well-known tools use it, from the Vue CLI to countless internal scripts.

For larger tools with plugins and richer prompts, frameworks like oclif or yargs offer more structure, and `parseArgs` in Node's standard library covers the simplest cases. Commander sits in the sweet spot for most command-line utilities.
