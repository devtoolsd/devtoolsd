---
name: tracing
slug: tracing
rank: 74
language: rust
description: Framework for instrumenting Rust programs with structured, event-based diagnostics and spans that work well with async code.
logo: https://github.com/tokio-rs.png?size=96
website: https://docs.rs/tracing
github: tokio-rs/tracing
year: 2019
pricing: free
open_source: true
license: MIT
library_type: logging
tags: [logging, tracing, rust, async, opentelemetry]
frameworks: [axum, actix-web]
related_libraries: [tokio]
---

Plain logging loses context in async programs, where many tasks interleave on the same thread. `tracing` adds spans, which record entering and leaving a unit of work, so each log event knows which request or task it belongs to. You attach fields like `user_id` rather than formatting strings.

Subscribers decide what to do with the data, from printing to the console to exporting OpenTelemetry traces. Axum, Tokio, and much of the ecosystem emit tracing events.

It has more concepts than `log`, which the crate can also bridge to. For any async Rust service, it is the recommended way to see what is going on.
