---
name: SOPS
slug: sops
rank: 52
website: https://getsops.io
description: Encrypts the values inside YAML, JSON, and env files while leaving keys readable, using KMS, age, or PGP.
tool_type: security
pricing: free
open_source: true
license: MPL-2.0
github: getsops/sops
logo: https://github.com/getsops.png?size=96
docs_url: https://getsops.io/docs
categories: [security]

tags: [encryption, gitops, kubernetes, age, kms]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Encrypts values but keeps structure visible in diffs
  - Keys from AWS KMS, GCP KMS, Azure Key Vault, age, and PGP
  - Edits files in your editor with transparent decryption
  - Works with Flux and Argo CD plugins
install: |
  brew install sops
---

SOPS solves how to store secrets in Git without everyone being able to read them. It encrypts only the values in a YAML or JSON file, so keys, comments, and layout stay visible in diffs and reviews, and decryption requires access to a key held in a cloud KMS or a local age key.

It originated at Mozilla and is now a CNCF project maintained in the getsops organization. GitOps tools such as Flux have built-in support for decrypting SOPS files at deploy time.

You are responsible for key management, and losing access to the key means losing the secrets. For Kubernetes, alternatives include External Secrets Operator and Sealed Secrets. SOPS is a simple option when you want secrets versioned with code.
