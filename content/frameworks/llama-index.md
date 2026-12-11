---
name: LlamaIndex
slug: llama-index
rank: 76
language: python
description: Data framework for connecting LLMs to your documents, with loaders, indexes, query engines, and agent workflows.
logo: https://github.com/run-llama.png?size=96
website: https://www.llamaindex.ai
github: run-llama/llama_index
year: 2022
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [ai, rag, retrieval, agents, documents, python]
related_frameworks: [langchain, haystack, langgraph, dspy]
features:
  - "Hundreds of data connectors via LlamaHub"
  - "Index and retriever abstractions for vector, keyword, and graph search"
  - "Query engines and chat engines over your data"
  - "Event-driven workflows for agents"
  - "LlamaParse for extracting text from complex PDFs"
install:
  pip: "pip install llama-index"
---

LlamaIndex started as a way to answer questions over your own documents and still does that better than most. You load data from PDFs, databases, Notion, or Slack, split it into nodes, build an index, and ask questions through a query engine. The retrieval pieces are thoughtfully designed, with options for hybrid search, reranking, and metadata filtering.

Over time it grew agent tools and an event-driven workflow system, so you can build multi-step pipelines that mix retrieval, tool calls, and generation. The company also sells LlamaParse, a hosted parser for messy documents, which is where many RAG projects actually fail.

LangChain overlaps with it, and the two are often compared. LlamaIndex feels more focused on data and retrieval, while LangChain covers a wider surface. If your application is mostly about reasoning over documents, start here.
