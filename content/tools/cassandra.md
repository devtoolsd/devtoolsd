---
name: Apache Cassandra
slug: cassandra
rank: 60
website: https://cassandra.apache.org
description: Distributed wide-column database built for high write throughput and availability across multiple data centers.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: apache/cassandra
logo: https://github.com/apache.png?size=96
docs_url: https://cassandra.apache.org/doc/latest
categories: [databases]

tags: [nosql, wide-column, distributed, high-availability, java]
platforms: [linux, macos]
languages: [java]
language: java
features:
  - Masterless ring architecture with no single point of failure
  - Tunable consistency per query
  - CQL, a SQL-like query language
  - Linear write scalability across data centers
install: |
  docker run -p 9042:9042 cassandra:5
---

Cassandra spreads data over a ring of equal nodes, so any node can accept writes and the cluster survives machine and data center failures. Facebook created it, drawing on Google's Bigtable and Amazon's Dynamo, and companies like Netflix and Apple use it for huge, always-on workloads.

You model tables around your queries, not around entities, and denormalization is normal. CQL looks like SQL but lacks joins and ad-hoc filtering. Consistency is tunable per request.

It is operationally demanding, with compaction, repair, and capacity planning to manage. Unless you need massive write volumes and multi-region availability, a simpler database will serve you better. ScyllaDB and managed offerings reduce some of the pain.
