---
name: Docling
slug: docling
rank: 52
website: https://docling-project.github.io/docling
description: IBM Research's open-source toolkit for converting PDFs, Office files, and images into structured Markdown or JSON for LLM pipelines.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: docling-project/docling
logo: https://github.com/docling-project.png?size=96
docs_url: https://docling-project.github.io/docling
categories: [agent-tools, data-engineering]
tags: [documents, pdf, parsing, rag, ocr]
platforms: [linux, macos, windows]
company: IBM
languages: [python]
language: python
features:
  - Layout analysis, reading order, and table extraction
  - OCR for scanned pages
  - Exports to Markdown, HTML, and JSON
  - Integrations with LangChain and LlamaIndex
install: |
  pip install docling
---

Docling turns hard documents into clean structured text. Its models detect layout, reading order, and tables, and it can run OCR on scans, which saves a lot of cleanup before chunking text for retrieval.

It runs locally, and a Hugging Face model powers the table recognition. Processing large PDFs is slower than simple text extraction, so use it where quality matters. Alternatives include Unstructured and MarkItDown.
