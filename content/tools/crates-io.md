---
name: crates.io
slug: crates-io
rank: 66
website: https://crates.io
description: The Rust community's package registry, where Cargo downloads crates, with immutable releases and automated documentation on docs.rs.
tool_type: platform
pricing: free
open_source: true
license: Apache-2.0 OR MIT
github: rust-lang/crates.io
logo: https://github.com/rust-lang.png?size=96
docs_url: https://doc.rust-lang.org/cargo/reference/publishing.html
categories: [package-managers]
tags: [rust, registry, packages, cargo, docs-rs]
platforms: [web]
company: Rust Foundation
languages: [rust]
language: rust
features:
  - Published versions cannot be overwritten
  - docs.rs builds documentation for every crate
  - Trusted publishing from CI
  - Sparse index for fast downloads
---

crates.io hosts Rust libraries and works hand in hand with Cargo. Releases are permanent, though they can be yanked to stop new users from depending on them, which keeps builds reproducible.

Docs for every crate appear automatically at docs.rs, a feature people love. Namespace squatting and malicious crates have been issues, and the team added measures such as trusted publishing and stricter policies.
