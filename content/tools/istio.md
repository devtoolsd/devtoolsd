---
name: Istio
slug: istio
rank: 60
website: https://istio.io
description: Service mesh for Kubernetes that adds traffic management, mutual TLS, and observability, with an ambient mode that avoids sidecars.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: istio/istio
logo: https://github.com/istio.png?size=96
docs_url: https://istio.io/latest/docs
categories: [kubernetes, networking]

tags: [service-mesh, envoy, mtls, kubernetes, cncf]
platforms: [linux]
languages: [go]
language: go
features:
  - Automatic mutual TLS between services
  - Traffic routing, retries, and canary releases
  - Telemetry for requests without code changes
  - Ambient mode that uses per-node proxies instead of sidecars
install: |
  istioctl install --set profile=demo
---

Istio puts a network layer between your services. It encrypts traffic with mutual TLS, routes requests by weight or header for canary releases, retries failures, and collects metrics, all without changing application code. It builds on Envoy proxies and became the best-known service mesh.

The classic design injects a sidecar proxy into each pod, which costs memory and complicates upgrades. Ambient mode, now generally available, moves much of the work to shared per-node components and optional waypoint proxies, which lowers overhead.

A mesh is a lot of machinery, and many teams adopt one too early. Consider it when you have dozens of services and real requirements for zero-trust networking or fine-grained traffic control. For simpler needs, an ingress controller and good observability go a long way.
