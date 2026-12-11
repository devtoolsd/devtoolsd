---
name: Terragrunt
slug: terragrunt
rank: 50
website: https://terragrunt.gruntwork.io
description: Thin wrapper for Terraform and OpenTofu that keeps configurations DRY across many environments and modules.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: gruntwork-io/terragrunt
logo: https://github.com/gruntwork-io.png?size=96
docs_url: https://terragrunt.gruntwork.io/docs
categories: [infrastructure-as-code]

tags: [terraform, opentofu, iac, wrapper, environments]
platforms: [macos, linux, windows]
company: Gruntwork
languages: [go]
language: go
features:
  - Generates backend and provider configuration
  - Dependencies between stacks with run-all
  - Inherits shared settings from parent folders
  - Works with Terraform and OpenTofu
install: |
  brew install terragrunt
---

Terragrunt addresses a pain that appears when you manage many Terraform root modules: repeated backend blocks, provider settings, and variable files. You write the shared parts once in a parent configuration, and each environment inherits them, along with a clear way to declare dependencies between stacks.

Its `run-all` command applies or plans multiple modules in the right order, which helps with layered infrastructure like network first, then databases, then apps.

It adds another tool and another config language to learn, and newer Terraform features have reduced some of the need. Teams with many accounts and regions still find it valuable. Smaller setups can stay with plain Terraform and workspaces.
