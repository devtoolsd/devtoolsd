---
name: TruffleHog
slug: trufflehog
rank: 54
website: https://trufflesecurity.com/trufflehog
description: Secret scanner that finds credentials across Git, cloud storage, and chat, and verifies whether they are still active.
tool_type: security
pricing: freemium
open_source: true
license: AGPL-3.0
github: trufflesecurity/trufflehog
logo: https://github.com/trufflesecurity.png?size=96
docs_url: https://docs.trufflesecurity.com
categories: [security]

tags: [secrets, scanning, verification, git, detectors]
platforms: [linux, macos, windows]
company: Truffle Security
languages: [go]
language: go
features:
  - Hundreds of detectors for specific services
  - Verifies findings by calling the provider's API
  - Scans Git, S3, Docker images, and more
  - Pre-commit and CI usage
install: |
  brew install trufflehog
---

TruffleHog goes a step beyond pattern matching. When it finds something that looks like an AWS key or a Stripe token, it can call the provider to check whether the credential is actually live, which sorts urgent findings from stale noise. Detectors exist for hundreds of services.

It scans Git history, files, container images, and cloud storage, and runs in CI or on demand.

Verification means it sends the secret to the third party, which is something to consider on sensitive results. The AGPL license also matters for embedding in a product. Together with Gitleaks, it forms a decent open-source secret-scanning toolkit.
