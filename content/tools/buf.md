---
name: Buf
slug: buf
rank: 44
website: https://buf.build
description: Modern toolchain for Protocol Buffers that lints schemas, detects breaking changes, generates code, and hosts shared schemas in a registry.
tool_type: api
pricing: freemium
open_source: true
license: Apache-2.0
github: bufbuild/buf
logo: https://github.com/bufbuild.png?size=96
docs_url: https://buf.build/docs
categories: [api-tools, build-tools]
tags: [protobuf, grpc, linting, schema-registry, connect]
platforms: [linux, macos, windows]
company: Buf
languages: [go]
language: go
features:
  - buf lint enforces schema style
  - buf breaking catches incompatible changes
  - Remote plugin generation and a schema registry
  - Connect RPC as a simpler alternative to gRPC
install: |
  brew install bufbuild/buf/buf
---

The protoc compiler works but is awkward to configure. Buf replaces it with a cleaner workflow: define modules in `buf.yaml`, lint them, compare against a previous version to find breaking changes, and generate code with managed plugins.

Its Connect protocol offers gRPC-compatible services that also work over plain HTTP from browsers. The registry is a hosted product, while the CLI is fully open source.
