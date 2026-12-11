---
name: marimo
slug: marimo
rank: 52
website: https://marimo.io
description: Reactive Python notebook stored as plain Python files, where changing a cell automatically updates everything that depends on it.
tool_type: editor
pricing: free
open_source: true
license: Apache-2.0
github: marimo-team/marimo
logo: https://github.com/marimo-team.png?size=96
docs_url: https://docs.marimo.io
categories: [notebooks, data-science]

tags: [notebooks, python, reactive, reproducible, apps]
platforms: [macos, linux, windows, web]
languages: [python]
language: python
features:
  - Reactive execution based on a dependency graph of cells
  - Notebooks are pure .py files that work with Git
  - Built-in UI elements such as sliders and dropdowns
  - Deploy as web apps or run as scripts
install: |
  pip install marimo
  marimo edit
---

marimo attacks the biggest complaints about Jupyter. It builds a dependency graph between cells, so when you change one, everything that uses its variables reruns automatically, and there is no hidden state from stale cells. Variables cannot be redefined in several places, which enforces cleaner code.

Notebooks are saved as ordinary Python files, which makes them readable in Git diffs, importable as modules, and runnable as scripts. Interactive UI elements bind to Python values, and a notebook can be served as an app.

It is younger than Jupyter, with a smaller extension ecosystem and fewer teaching materials. For new data projects where reproducibility matters, it is an appealing alternative that is easy to try.
