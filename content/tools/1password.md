---
name: 1Password
slug: 1password
rank: 74
website: https://1password.com
description: Password manager with developer features including a CLI, SSH agent, and secret references for scripts and CI.
tool_type: security
pricing: paid
open_source: false
docs_url: https://developer.1password.com
categories: [security]

tags: [passwords, secrets, ssh, cli, passkeys]
platforms: [windows, macos, linux, web]
company: 1Password
features:
  - Stores passwords, passkeys, and API keys
  - op CLI to read secrets in scripts
  - SSH agent that signs with keys held in the vault
  - Secret references so config files hold pointers, not values
  - Git commit signing with SSH keys
install: |
  brew install --cask 1password-cli
---

1Password is a polished password manager that developers also use as a secrets tool. The `op` CLI reads items into scripts, so you can write `op://Private/Stripe/key` in a config file instead of the real key, and `op run` injects it at execution time. The SSH agent signs with keys that never touch disk, and the same keys can sign Git commits.

Teams can share vaults with fine-grained permissions, and integrations exist for GitHub Actions, Kubernetes, and Terraform.

It is closed source and subscription-based. Bitwarden is the open-source rival, and dedicated secrets managers like Vault suit large infrastructure. For individual developers and small teams, it removes a lot of `.env` file sprawl.
