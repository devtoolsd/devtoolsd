---
name: Cilium
slug: cilium
rank: 66
website: https://cilium.io
description: eBPF-based networking, security, and observability for Kubernetes, a CNCF graduated project and default CNI on several clouds.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: cilium/cilium
logo: https://github.com/cilium.png?size=96
docs_url: https://docs.cilium.io
categories: [kubernetes, networking]

tags: [ebpf, cni, kubernetes, network-policy, hubble]
platforms: [linux]
languages: [go]
language: go
features:
  - Pod networking and load balancing implemented with eBPF
  - Network policies at layers 3 to 7
  - Hubble for flow visibility
  - Cluster mesh for multi-cluster connectivity
install: |
  cilium install
---

Cilium implements Kubernetes networking using eBPF, a Linux kernel feature that lets programs run safely inside the kernel. That allows packet handling that is faster than traditional iptables rules, especially in large clusters, and enables detailed policy based on identities and even HTTP paths.

Hubble, its observability layer, shows which services talk to which and why packets were dropped, which saves a great deal of debugging time. Several managed Kubernetes services use it as their default network plugin.

It requires a recent Linux kernel and some understanding of how it works, and troubleshooting involves new tools. Platform teams running sizeable clusters tend to like it. Small clusters are fine with simpler CNIs.
