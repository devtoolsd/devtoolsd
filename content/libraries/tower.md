---
name: Tower
slug: tower
rank: 52
language: rust
description: Modular, reusable components for building robust networking clients and servers in Rust, based on a Service trait with middleware layers.
logo: https://github.com/tower-rs.png?size=96
website: https://docs.rs/tower
github: tower-rs/tower
year: 2018
pricing: free
open_source: true
license: MIT
library_type: http
tags: [middleware, services, networking, async, rust]
frameworks: [axum]
related_libraries: [hyper, tokio]
---

Tower defines a simple abstraction, an asynchronous function from request to response, and offers layers for timeouts, retries, rate limits, and load balancing. Axum and Tonic are built on it.

The generic types can be intimidating. Understanding Tower unlocks the middleware ecosystem around Axum.
