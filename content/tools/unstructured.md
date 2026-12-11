---
name: Unstructured
slug: unstructured
rank: 46
website: https://unstructured.io
description: Library and platform for ingesting and chunking many document types into clean elements for retrieval and fine-tuning.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: Unstructured-IO/unstructured
logo: https://github.com/Unstructured-IO.png?size=96
docs_url: https://docs.unstructured.io
categories: [agent-tools, data-engineering]
tags: [documents, etl, chunking, rag, parsing]
platforms: [linux, macos, windows]
languages: [python]
language: python
features:
  - Partitions PDFs, HTML, emails, and Office files into elements
  - Chunking strategies for retrieval
  - Connectors for cloud storage and databases
  - Open-source library plus managed API
install: |
  pip install unstructured
---

Unstructured splits documents into labeled elements like titles, paragraphs, tables, and list items, which gives downstream chunking something meaningful to work with. Connectors pull files from S3, SharePoint, and similar sources into the pipeline.

The hosted platform handles heavier models and scale. The open-source library covers many formats but quality varies by file type, so test with your own documents.
