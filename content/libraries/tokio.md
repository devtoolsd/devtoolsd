---
name: Tokio
slug: tokio
rank: 92
language: rust
description: Async runtime for Rust, event-driven, non-blocking I/O, task scheduling, and networking primitives.
website: https://tokio.rs
github: tokio-rs/tokio
year: 2016
pricing: free
open_source: true
license: MIT
library_type: async
tags: [async, runtime, networking, io, rust, concurrency]
frameworks: [axum, actix-web, rocket]
related_libraries: [serde, rayon]
---

Tokio is the de facto async runtime for Rust, virtually every async Rust project targets its executor. It provides a multi-threaded scheduler, async TCP/UDP sockets, timers, and a channel ecosystem (`mpsc`, `oneshot`, `broadcast`). Axum, Tonic, and Reqwest all run on Tokio.

Tokio provides the runtime, timers, networking, and synchronization primitives that most async Rust code relies on, and libraries like Axum, Hyper, and reqwest build on it. Understanding its task model and avoiding blocking calls on its worker threads are the main skills to develop. Alternatives like async-std and smol exist, but Tokio dominates.
