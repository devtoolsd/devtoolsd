---
name: HashiCorp Vault
slug: vault
rank: 74
website: https://www.vaultproject.io
description: Secrets management system that stores, rotates, and generates credentials with strong access control and audit logging.
tool_type: security
pricing: freemium
open_source: false
license: BUSL-1.1
github: hashicorp/vault
logo: https://github.com/hashicorp.png?size=96
docs_url: https://developer.hashicorp.com/vault/docs
categories: [security]

tags: [secrets, encryption, pki, dynamic-credentials, hashicorp]
platforms: [linux, macos, windows]
company: HashiCorp
languages: [go]
language: go
features:
  - Key-value secrets with versioning
  - Dynamic credentials for databases and clouds
  - PKI, transit encryption, and SSH signing
  - Fine-grained policies and audit devices
install: |
  brew tap hashicorp/tap
  brew install hashicorp/tap/vault
---

Vault centralizes secrets so they do not live in environment files and wikis. Applications authenticate to it, then fetch passwords or tokens, and policies control exactly who can read what. Its audit log records every access.

The standout feature is dynamic secrets. Instead of a long-lived database password, Vault creates a short-lived user on demand and removes it later, limiting the damage from a leak. It also acts as a certificate authority and offers encryption as a service.

Running it well, including unsealing and high availability, is nontrivial. Like Terraform, it moved to the Business Source License in 2023, and the community fork OpenBao continues under the Linux Foundation with an open license. Cloud secret managers cover simpler needs.
