---
name: Sentence Transformers
slug: sentence-transformers
rank: 62
language: python
description: Python framework for computing text and image embeddings, rerankers, and sparse encoders, used throughout retrieval and RAG pipelines.
logo: https://github.com/huggingface.png?size=96
website: https://www.sbert.net
github: huggingface/sentence-transformers
year: 2019
pricing: free
open_source: true
license: Apache-2.0
library_type: other
tags: [embeddings, nlp, rag, semantic-search, huggingface]
frameworks: [transformers, pytorch, langchain]
related_libraries: [pydantic]
---

Sentence Transformers turns text into vectors where similar meaning means nearby points. A few lines of code load a model from the Hugging Face Hub, encode sentences, and compare them with cosine similarity. That is the foundation of semantic search and retrieval for LLM applications.

It also supports cross-encoders for reranking results and fine-tuning your own embedding model on domain data. Many vector databases and frameworks use it for local embeddings.

Models vary widely in quality and size, so test a few on your own data. Hosted embedding APIs are simpler to use but send data off your machines. For local, private, and customizable embeddings, this is the standard library.
