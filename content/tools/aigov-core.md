---
name: AIGov Core
slug: aigov-core
rank: 25
website: https://github.com/AIGovDev/aigov-core
description: Self-hosted AI governance runtime for policy-gated evidence and verifiable audit exports.
tool_type: security
pricing: free
open_source: true
license: AGPL-3.0
github: AIGovDev/aigov-core
docs_url: https://github.com/AIGovDev/aigov-core#readme
categories: [security]
tags: [ai-governance, audit-trail, policy-engine]
languages: [rust, python]
language: rust
featured: false
---

AIGov Core accepts structured governance evidence, records it in a tenant-scoped ledger, and exposes policy-derived verdicts. Teams can export a ledger and use the verifier to check the integrity of the exported records.

The public integration examples distinguish an authorization decision, a tool response, and an independently observed change in the target system. A valid export establishes record integrity within its verification scope, not that every external effect was observed or prevented.
