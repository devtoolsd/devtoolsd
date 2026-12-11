---
name: Jupyter
slug: jupyter
rank: 86
website: https://jupyter.org
description: Interactive notebook environment for mixing code, output, and prose, central to data science and teaching.
tool_type: editor
pricing: free
open_source: true
license: BSD-3-Clause
github: jupyter/notebook
logo: https://github.com/jupyter.png?size=96
docs_url: https://docs.jupyter.org
categories: [notebooks, data-science]

tags: [notebooks, python, data-science, interactive, jupyterlab]
platforms: [windows, macos, linux, web]
languages: [python]
language: python
features:
  - Cells of code, Markdown, and rich output
  - Kernels for Python, R, Julia, and many other languages
  - JupyterLab and classic Notebook interfaces
  - JupyterHub for multi-user deployments
  - Widely supported in VS Code and cloud services
install: |
  pip install jupyterlab
  jupyter lab
---

Jupyter notebooks changed how people explore data. You write a few lines, run the cell, and see the output, including charts and tables, right below. The notebook records your reasoning along with the results, which makes it ideal for analysis, teaching, and sharing experiments.

The project supports many languages through kernels, and the same file format runs in JupyterLab, VS Code, Google Colab, and countless hosted platforms. JupyterHub serves notebooks to classes and teams.

Notebooks have well-known problems. Hidden state from running cells out of order causes irreproducible results, diffs are noisy in Git, and code in notebooks is hard to test. Many teams move finished logic into modules and keep notebooks for exploration. Marimo is a newer approach that tackles those issues.
