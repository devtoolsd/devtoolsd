---
name: Linkerd
slug: linkerd
rank: 44
website: https://linkerd.io
description: Lightweight service mesh for Kubernetes focused on simplicity, security by default, and a small Rust-based data plane.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: linkerd/linkerd2
logo: https://github.com/linkerd.png?size=96
docs_url: https://linkerd.io/docs
categories: [kubernetes, networking]
tags: [service-mesh, kubernetes, mtls, cncf, rust]
platforms: [linux]
company: Buoyant
languages: [go, rust]
language: go
features:
  - Automatic mutual TLS between pods
  - Very small Rust proxies
  - Golden metrics and traffic splitting
  - Simple install and upgrade
install: |
  linkerd install --crds | kubectl apply -f -
---

Linkerd was the original service mesh and has stayed focused on being easy to run. Its proxies are small, it enables mutual TLS by default, and it reports success rates and latencies for every service without code changes.

Since 2024, Buoyant has published stable releases only for paying customers, with the open-source project providing edge releases, which surprised parts of the community. Check the current release model before you rely on it. Istio and Cilium are alternatives.
