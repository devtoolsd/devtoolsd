---
name: RAGFlow
slug: ragflow
rank: 50
website: https://ragflow.io
description: Open-source retrieval-augmented generation engine with deep document parsing, chunking templates, and agent workflows.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: infiniflow/ragflow
logo: https://github.com/infiniflow.png?size=96
docs_url: https://ragflow.io/docs
categories: [ai-app-builders, llm-platforms]
tags: [rag, documents, parsing, agents, self-hosted]
platforms: [web, linux]
languages: [python]
language: python
features:
  - Layout-aware parsing of PDFs, tables, and scans
  - Templates for chunking by document type
  - Citations that link answers back to sources
  - Docker Compose deployment
install: |
  docker compose -f docker/docker-compose.yml up -d
---

Many RAG projects fail at the first step, turning messy documents into usable text. RAGFlow puts effort into parsing layout, tables, and scanned pages, then shows where each answer came from so reviewers can check it.

It ships as a full application with a web interface, so it suits teams that want a working knowledge base quickly instead of assembling libraries. The Docker stack is heavy, with several services, so plan resources.
