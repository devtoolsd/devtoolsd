---
name: Protocol Buffers
slug: protobuf
rank: 66
website: https://protobuf.dev
description: Google's language-neutral mechanism for serializing structured data, defined in .proto files and compiled into code for many languages.
tool_type: api
pricing: free
open_source: true
license: BSD-3-Clause
github: protocolbuffers/protobuf
logo: https://github.com/protocolbuffers.png?size=96
docs_url: https://protobuf.dev/overview
categories: [api-tools, build-tools]
tags: [serialization, schema, grpc, binary, interoperability]
platforms: [linux, macos, windows]
company: Google
languages: [cpp]
language: cpp
features:
  - Compact binary encoding
  - Schemas that evolve with field numbers
  - Generated code for C++, Java, Python, Go, and more
  - The default format for gRPC
install: |
  brew install protobuf
---

Protobuf describes messages in a schema and produces fast, small binary encodings. Adding fields is backward compatible when you follow its rules, which is why it is popular for services that evolve over time.

It is less friendly to debug than JSON, since payloads are not human-readable. Tools like Buf improve linting and breaking-change detection, and gRPC builds on it.
