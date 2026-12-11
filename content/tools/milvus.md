---
name: Milvus
slug: milvus
rank: 70
website: https://milvus.io
description: Scalable open-source vector database from the LF AI and Data Foundation, designed for billions of vectors.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: milvus-io/milvus
logo: https://github.com/milvus-io.png?size=96
docs_url: https://milvus.io/docs
categories: [vector-databases, databases]

tags: [vector-search, go, cpp, distributed, kubernetes]
platforms: [linux, macos, windows]
languages: [go, cpp]
language: go
features:
  - Distributed architecture that separates storage and compute
  - Many index types, including HNSW, IVF, and DiskANN
  - GPU-accelerated indexing
  - Milvus Lite for embedded use and Zilliz Cloud as a managed option
install: |
  pip install pymilvus
---

Milvus targets scale. Its architecture separates storage from compute and runs on Kubernetes, which lets it handle collections with billions of vectors and many concurrent queries. It offers a long list of index types, including GPU-accelerated ones, so you can tune for recall, speed, or cost.

For smaller jobs there is Milvus Lite, a version that runs inside a Python process, and Zilliz Cloud provides a managed service. The project is hosted by the LF AI and Data Foundation.

The full distributed deployment is a serious piece of infrastructure with several components to run. If you only have a few million vectors, simpler options will serve you well. If you are building search over a huge catalog, Milvus is built for that.
