---
name: k3s
slug: k3s
rank: 66
website: https://k3s.io
description: Lightweight, certified Kubernetes distribution packaged as a single small binary, popular for edge, IoT, and homelabs.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: k3s-io/k3s
logo: https://github.com/k3s-io.png?size=96
docs_url: https://docs.k3s.io
categories: [kubernetes]

tags: [kubernetes, lightweight, edge, homelab, rancher]
platforms: [linux]
company: SUSE
languages: [go]
language: go
features:
  - Single binary under 100 MB
  - Uses SQLite by default, with options for etcd or external databases
  - Bundled ingress, load balancer, and local storage
  - Runs on ARM, including Raspberry Pi
install: |
  curl -sfL https://get.k3s.io | sh -
---

k3s strips Kubernetes down to what a small machine needs. It runs as one binary, uses SQLite for storage by default, and bundles an ingress controller, service load balancer, and local storage so a working cluster appears with a single install command. It runs happily on a Raspberry Pi.

Rancher built it for edge and IoT, and it has become the default for homelabs and small production clusters where the full weight of upstream Kubernetes is unnecessary. It remains conformant, so standard manifests and Helm charts work.

Its simplicity hides some decisions, and you will still need to think about storage, backups, and upgrades. For a single VPS running a few services, plain Docker Compose may be even simpler. When you want real Kubernetes at small scale, k3s is the usual answer.
