---
name: FAISS
slug: faiss
rank: 70
language: cpp
description: Meta's library for efficient similarity search and clustering of dense vectors, with CPU and GPU implementations.
logo: https://github.com/facebookresearch.png?size=96
website: https://faiss.ai
github: facebookresearch/faiss
year: 2017
pricing: free
open_source: true
license: MIT
library_type: database
tags: [vector-search, similarity, embeddings, gpu, c-plus-plus]
frameworks: [langchain, pytorch]
related_libraries: [sentence-transformers]
---

FAISS is the engine behind many early vector search systems. It provides indexes for exact and approximate nearest neighbor search, including IVF, HNSW, and product quantization, which compress vectors to fit billions in memory. GPU versions speed up large-scale search.

It is a library rather than a database, so there is no server, persistence layer, or metadata filtering. LangChain and LlamaIndex can use it as an in-memory store.

For applications that need updates, filters, and a network API, a vector database such as Qdrant or pgvector is usually a better fit. FAISS remains the tool for research, offline batch jobs, and as a component inside other systems.
