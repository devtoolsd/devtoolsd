---
name: etcd
slug: etcd
rank: 54
website: https://etcd.io
description: Strongly consistent distributed key-value store that holds the state of Kubernetes clusters, built on the Raft protocol.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: etcd-io/etcd
logo: https://github.com/etcd-io.png?size=96
docs_url: https://etcd.io/docs
categories: [databases, infrastructure-as-code]

tags: [key-value, raft, consensus, kubernetes, cncf]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Linearizable reads and writes using Raft consensus
  - Watch API for streaming changes
  - Leases and transactions
  - CNCF graduated project
install: |
  brew install etcd
---

etcd is a small, reliable key-value store for the data that must never be inconsistent: cluster membership, leader election, and configuration. Kubernetes keeps all its state in etcd, which is how most people end up depending on it without seeing it.

It uses the Raft consensus algorithm to keep a cluster of three or five nodes in agreement, and its watch API lets clients react to changes instantly. Leases and transactions support distributed locks and coordination.

It is not a general-purpose database and is not meant to hold large amounts of data. Treat it carefully if you run it yourself, with SSD storage, regular backups, and an odd number of members. If you use managed Kubernetes, the provider usually runs it for you.
