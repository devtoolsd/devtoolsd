---
name: Doxygen
slug: doxygen
rank: 44
website: https://www.doxygen.nl
description: Documentation generator for C++, C, Java, and other languages that creates references and call graphs from specially formatted comments.
tool_type: build
pricing: free
open_source: true
license: GPL-2.0
github: doxygen/doxygen
docs_url: https://www.doxygen.nl/manual
categories: [documentation, build-tools]
tags: [docs, cpp, c, api-reference, diagrams]
platforms: [linux, macos, windows]
languages: [cpp]
language: cpp
features:
  - Extracts documentation from source comments
  - Class diagrams and call graphs through Graphviz
  - Output as HTML, LaTeX, and man pages
  - Supports many languages
install: |
  brew install doxygen
---

Doxygen has documented C and C++ code for decades. It parses headers and comment blocks, links related symbols, and draws inheritance and collaboration diagrams.

The default look is dated, though themes exist, and many projects now pair it with Sphinx through Breathe. For native code bases it remains the standard.
