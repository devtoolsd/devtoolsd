---
name: NetworkX
slug: networkx
rank: 52
language: python
description: Python package for creating, manipulating, and analyzing graphs and networks, with a large collection of standard algorithms.
logo: https://github.com/networkx.png?size=96
website: https://networkx.org
github: networkx/networkx
year: 2005
pricing: free
open_source: true
license: BSD-3-Clause
tool_type: data
tags: [graphs, networks, algorithms, python, analysis]
related_frameworks: [numpy, scipy, pandas]
features:
  - "Directed, undirected, and multigraphs"
  - "Shortest paths, centrality, and community detection"
  - "Simple drawing with matplotlib"
  - "Readers and writers for many formats"
install:
  pip: "pip install networkx"
---

NetworkX is the standard way to experiment with graph data in Python, from social networks to dependency graphs. It trades speed for convenience, so very large graphs may need igraph, graph-tool, or a graph database.

Backends such as cuGraph can accelerate its API on GPUs. Use it for exploration and teaching.
