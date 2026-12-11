---
name: Tonic
slug: tonic
rank: 52
language: rust
description: Native gRPC implementation for Rust built on Hyper and Tower, with async support, code generation from protobuf, and TLS.
logo: https://github.com/hyperium.png?size=96
website: https://docs.rs/tonic
github: hyperium/tonic
year: 2019
pricing: free
open_source: true
license: MIT
library_type: http
tags: [grpc, protobuf, rust, rpc, async]
frameworks: [axum]
related_libraries: [hyper, tokio]
---

Tonic generates Rust server and client code from `.proto` files and handles streaming, interceptors, and health checks. It is the standard way to write gRPC services in Rust.

It works well with Axum for serving gRPC and REST on one port. Build times grow with large protobuf definitions.
