---
name: Sphinx
slug: sphinx
rank: 56
website: https://www.sphinx-doc.org
description: Documentation generator that turns reStructuredText or Markdown into HTML, PDF, and more, and powers the official Python docs.
tool_type: build
pricing: free
open_source: true
license: BSD-2-Clause
github: sphinx-doc/sphinx
logo: https://github.com/sphinx-doc.png?size=96
docs_url: https://www.sphinx-doc.org/en/master
categories: [documentation, build-tools]
tags: [docs, python, restructuredtext, autodoc, extensions]
platforms: [linux, macos, windows]
languages: [python]
language: python
features:
  - Generates API docs from Python docstrings with autodoc
  - Cross-references across projects
  - Themes and extensions
  - Output as HTML, LaTeX, ePub
install: |
  pip install sphinx
---

Sphinx was created for the Python documentation and became the standard for libraries and books. Its autodoc extension builds reference pages from docstrings, and intersphinx links to other projects' docs.

The reStructuredText syntax is a barrier for people used to Markdown, though MyST adds Markdown support. Newer tools such as MkDocs and Zensical are simpler for narrative docs, while Sphinx remains strong for large API references.
