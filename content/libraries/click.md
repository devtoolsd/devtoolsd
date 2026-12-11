---
name: Click
slug: click
rank: 74
language: python
description: Composable command-line interface toolkit for Python, decorators turn functions into commands with options, arguments, and help text.
website: https://click.palletsprojects.com
github: pallets/click
year: 2014
pricing: free
open_source: true
license: BSD-3-Clause
library_type: cli
tags: [cli, argparse, commands, python, terminal, devtools]
frameworks: [flask]
related_libraries: [rich]
---

Click uses a decorator-based API, `@click.command()`, `@click.option()`, and `@click.argument()` transform any Python function into a fully featured CLI with automatic `--help` generation, type coercion, and shell completion. Flask uses Click for its own CLI; FastAPI and many ML tools build CLIs on top of it.

Click builds command-line tools from decorated functions, and groups let you nest subcommands in the style of Git. It handles help text, prompts, and shell completion for you. Typer, which builds on Click and uses type hints, is a popular alternative for newer code, and both are maintained by active communities.
