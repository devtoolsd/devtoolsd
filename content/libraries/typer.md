---
name: Typer
slug: typer
rank: 72
language: python
description: Library for building command-line apps in Python using type hints, from the creator of FastAPI.
logo: https://github.com/fastapi.png?size=96
website: https://typer.tiangolo.com
github: fastapi/typer
year: 2019
pricing: free
open_source: true
license: MIT
library_type: cli
tags: [cli, python, type-hints, click, rich]
frameworks: [fastapi]
related_libraries: [click, rich]
---

Typer turns a normal Python function with type annotations into a command-line program. Parameters become arguments or options, types are validated, and help text and shell completion are generated. It uses Click underneath and Rich for nice output.

It was created by Sebastián Ramírez, who made FastAPI, and has the same focus on editor support and good docs.

For simple scripts, `argparse` in the standard library needs no dependency. For anything with subcommands and polish, Typer is more pleasant. Because it builds on Click, you can drop down to Click features when needed.
