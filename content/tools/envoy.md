---
name: Envoy
slug: envoy
rank: 72
website: https://www.envoyproxy.io
description: High-performance edge and service proxy originally built at Lyft, and the data plane behind Istio and many gateways.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: envoyproxy/envoy
logo: https://github.com/envoyproxy.png?size=96
docs_url: https://www.envoyproxy.io/docs
categories: [networking]

tags: [proxy, service-mesh, load-balancing, http2, grpc, cncf]
platforms: [linux, macos]
languages: [cpp]
language: cpp
features:
  - HTTP/2, HTTP/3, and gRPC support
  - Dynamic configuration through xDS APIs
  - Rich observability and tracing hooks
  - Filter chains and WebAssembly extensions
install: |
  docker run -p 10000:10000 envoyproxy/envoy
---

Envoy is a proxy written in C++ for cloud-native traffic. Lyft built it to handle service-to-service communication, and it is now a CNCF graduated project that sits under Istio, many API gateways, and cloud load balancers. Its dynamic configuration APIs, known as xDS, let a control plane change routing in real time.

It exposes detailed metrics, access logs, and tracing, which is why observability tools integrate easily. Filters and WebAssembly modules extend its behavior.

You seldom run Envoy by hand, since its configuration is verbose. Most people meet it through a gateway or mesh. If you are building infrastructure or debugging weird proxy behavior, understanding its listeners, clusters, and routes is valuable.
