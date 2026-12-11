---
name: Consul
slug: consul
rank: 44
website: https://developer.hashicorp.com/consul
description: HashiCorp's service discovery and configuration tool with a key-value store, health checks, and a service mesh.
tool_type: devops
pricing: freemium
open_source: false
license: BUSL-1.1
github: hashicorp/consul
logo: https://github.com/hashicorp.png?size=96
docs_url: https://developer.hashicorp.com/consul/docs
categories: [networking, infrastructure-as-code]
tags: [service-discovery, service-mesh, key-value, hashicorp, raft]
platforms: [linux, macos, windows]
company: HashiCorp
languages: [go]
language: go
features:
  - DNS and HTTP interfaces to find services
  - Health checks that remove unhealthy instances
  - Key-value store for configuration
  - Service mesh with mutual TLS
install: |
  brew install hashicorp/tap/consul
---

Consul answers the question of where a service lives and whether it is healthy. Services register themselves, and clients look them up through DNS or an API, with health checks keeping the list honest.

It pairs with Nomad and Vault in HashiCorp shops, but Kubernetes provides most of this natively, so Consul matters mostly for mixed environments. Like other HashiCorp products, it uses the Business Source License.
