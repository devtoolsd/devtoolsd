---
name: gRPC
slug: grpc
rank: 76
website: https://grpc.io
description: High-performance, open-source RPC framework from Google that uses HTTP/2 and Protocol Buffers, with code generation in many languages.
tool_type: api
pricing: free
open_source: true
license: Apache-2.0
github: grpc/grpc
logo: https://github.com/grpc.png?size=96
docs_url: https://grpc.io/docs
categories: [api-tools]

tags: [rpc, protobuf, http2, microservices, streaming]
platforms: [linux, macos, windows]
company: Google
languages: [cpp]
language: cpp
features:
  - Service contracts defined in .proto files
  - Generated client and server code for a dozen languages
  - Bidirectional streaming over HTTP/2
  - Deadlines, interceptors, and load balancing
install: |
  # install protoc and the plugin for your language, for example
  pip install grpcio grpcio-tools
---

gRPC lets services call each other as if invoking local functions. You define messages and services in a `.proto` file, run the generator, and get typed clients and servers in Go, Java, Python, C#, and more. Under the hood, binary Protocol Buffers over HTTP/2 make it compact and fast, and streaming works in both directions.

It is a natural fit for internal microservice traffic in polyglot systems, and it is a CNCF project used widely at large companies.

Browsers cannot call it directly without a proxy such as gRPC-Web or Connect, and debugging binary payloads is harder than reading JSON. For public APIs, REST or GraphQL is still more common. Choose gRPC when you control both sides and care about efficiency and strict contracts.
