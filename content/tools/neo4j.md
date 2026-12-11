---
name: Neo4j
slug: neo4j
rank: 60
website: https://neo4j.com
description: The leading graph database, storing data as nodes and relationships and queried with the Cypher language.
tool_type: database
pricing: freemium
open_source: true
license: GPL-3.0 (Community Edition)
github: neo4j/neo4j
logo: https://github.com/neo4j.png?size=96
docs_url: https://neo4j.com/docs
categories: [databases]

tags: [graph, nosql, cypher, relationships, knowledge-graph]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Property graph model with labeled nodes and relationships
  - Cypher query language
  - Graph algorithms library
  - Vector indexes for GraphRAG
  - AuraDB managed cloud
install: |
  docker run -p 7474:7474 -p 7687:7687 neo4j
---

Graph databases make questions about connections cheap. Who is within three hops of this account? Which products do people who bought this also buy? Neo4j stores relationships directly, so traversals follow pointers instead of running expensive joins, and the Cypher language reads almost like an ASCII drawing of the pattern you want.

It is used for fraud detection, recommendations, network analysis, and increasingly for knowledge graphs that feed language models, with vector indexes added to support that.

The Community Edition is GPL-3.0, while clustering and some operational features need the commercial Enterprise Edition. Graphs are a specialized fit, so use one when relationships are the point of your data, not because the model looks elegant.
