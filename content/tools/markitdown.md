---
name: MarkItDown
slug: markitdown
rank: 48
website: https://github.com/microsoft/markitdown
description: Microsoft's lightweight Python tool for converting files such as PDF, Word, Excel, and PowerPoint into Markdown for LLM use.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: microsoft/markitdown
logo: https://github.com/microsoft.png?size=96
company: Microsoft
categories: [agent-tools, cli-utilities]
tags: [markdown, conversion, documents, llm, mcp]
platforms: [linux, macos, windows]
languages: [python]
language: python
features:
  - Converts Office files, PDFs, HTML, audio, and images to Markdown
  - Command-line tool and Python API
  - MCP server for agents
  - Plugin support for extra formats
install: |
  pip install 'markitdown[all]'
---

Models read Markdown comfortably, and MarkItDown makes it easy to get there from common file types. A single command converts a spreadsheet or slide deck into text with headings and tables preserved, and an MCP server lets agents call it directly.

It favors speed and simplicity over perfect layout fidelity. For complicated PDFs, Docling or a commercial parser will do better.
