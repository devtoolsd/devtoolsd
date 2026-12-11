---
name: HAProxy
slug: haproxy
rank: 60
website: https://www.haproxy.org
description: Fast, reliable TCP and HTTP load balancer used for years at the front of high-traffic sites.
tool_type: devops
pricing: free
open_source: true
github: haproxy/haproxy
logo: https://github.com/haproxy.png?size=96
docs_url: https://docs.haproxy.org
categories: [networking]

tags: [load-balancer, proxy, tcp, http, high-availability]
platforms: [linux]
languages: [c]
language: c
features:
  - Layer 4 and layer 7 load balancing
  - Health checks, stick tables, and ACLs
  - Detailed runtime statistics
  - Very low resource use at high throughput
install: |
  sudo apt install haproxy
---

HAProxy has been balancing traffic since 2000 and is respected for stability and speed. It handles both raw TCP and HTTP, distributes requests across servers with health checks, and provides detailed stats on every frontend and backend.

Stick tables, a built-in in-memory store, let you implement rate limiting and session persistence without extra services, and ACLs allow complex routing rules.

Its configuration is explicit and clear once learned. A paid enterprise edition and a Kubernetes ingress controller exist. If you need a dedicated load balancer with predictable behavior, HAProxy is a first-rate choice, though many teams use their cloud's managed load balancer instead.
