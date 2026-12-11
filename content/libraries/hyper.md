---
name: hyper
slug: hyper
rank: 66
language: rust
description: Fast, correct, low-level HTTP library for Rust that powers reqwest, axum, and much of the Rust web ecosystem.
logo: https://github.com/hyperium.png?size=96
website: https://hyper.rs
github: hyperium/hyper
year: 2014
pricing: free
open_source: true
license: MIT
library_type: http
tags: [http, rust, server, client, http2]
frameworks: [axum]
related_libraries: [reqwest, tokio]
---

Hyper implements HTTP/1 and HTTP/2 in Rust with a focus on correctness and performance. It is intentionally low-level, giving you requests and responses without routing or conveniences, so most developers use it through reqwest for clients and Axum for servers.

Cloud providers and projects like Cloudflare, AWS tools, and the Linkerd proxy build on it.

You rarely need to depend on it directly unless you are creating a framework or need precise control over connections. Understanding it helps when debugging network behavior in Rust applications.
