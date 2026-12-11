---
name: Cosign
slug: cosign
rank: 52
website: https://docs.sigstore.dev/cosign/signing/overview/
description: Signs and verifies container images and other artifacts, with keyless signing based on short-lived certificates and OIDC identities.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: sigstore/cosign
logo: https://github.com/sigstore.png?size=96
docs_url: https://docs.sigstore.dev/cosign/signing/overview/
categories: [security, containers]

tags: [supply-chain, signing, sigstore, containers, sbom]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Sign and verify OCI images in a registry
  - Keyless signing with GitHub or Google identity
  - Attach SBOMs and attestations
  - Policy verification for Kubernetes admission
install: |
  brew install cosign
---

Cosign is part of Sigstore, a Linux Foundation project aimed at supply chain security. You sign a container image after building it, and anyone can verify that signature before running it. In keyless mode your CI identity, such as a GitHub Actions workflow, receives a short-lived certificate, so you never manage long-term private keys.

Signatures and attestations are stored alongside the image in the registry, and Kubernetes admission controllers can require them.

Signing proves who built something, not that it is safe, and verification only helps if consumers actually check. Pair it with SBOMs and scanning. For teams worried about dependency tampering, it is one of the most practical steps available.
