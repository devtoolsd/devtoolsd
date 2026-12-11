---
name: CockroachDB
slug: cockroachdb
rank: 54
website: https://www.cockroachlabs.com
description: Distributed SQL database compatible with the PostgreSQL wire protocol, built to survive node, zone, and region failures.
tool_type: database
pricing: freemium
open_source: false
docs_url: https://www.cockroachlabs.com/docs
categories: [databases]

tags: [sql, distributed, postgres-compatible, resilient, multi-region]
platforms: [linux, macos, windows]
company: Cockroach Labs
languages: [go]
language: go
features:
  - Serializable transactions across a cluster
  - Automatic replication and rebalancing
  - Multi-region tables with locality controls
  - Postgres wire compatibility
  - Managed cloud service
install: |
  brew install cockroachdb/tap/cockroach
---

CockroachDB aims to give you a SQL database that does not go down. Data is split into ranges replicated across nodes using Raft, so losing a machine or even an availability zone does not interrupt service. You connect with Postgres drivers, and it adds the ability to pin data to regions for latency or compliance reasons.

It is a strong fit when you need strict consistency across regions, which is hard to get from a single-node database. The managed service removes much of the operational burden.

Distributed transactions cost latency, and some Postgres features are unsupported or behave differently. The license changed in 2024 to a proprietary one with a free tier for smaller organizations, so it is no longer open source. Start with ordinary Postgres unless you truly need multi-region writes.
