---
name: reqwest
slug: reqwest
rank: 82
language: rust
description: Ergonomic, batteries-included HTTP client for Rust with async and blocking APIs, JSON, cookies, and TLS support.
website: https://docs.rs/reqwest
github: seanmonstar/reqwest
year: 2016
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: http
tags: [http, client, rust, async, json]
frameworks: [axum, actix-web]
related_libraries: [tokio, serde, requests]
---

reqwest is to Rust what `requests` is to Python: the easy way to make HTTP calls. `reqwest::get(url).await?.json::<T>().await?` fetches and deserializes JSON with Serde in one line, and it handles redirects, cookies, proxies, and TLS.

It builds on Tokio and Hyper, offers a blocking client for simple scripts, and supports streaming and multipart uploads.

Dependencies and compile times grow with its features, so pick the TLS backend and features you need. It is the default choice in Rust applications and many SDKs, including those for model APIs.
