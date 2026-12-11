---
name: OpenTofu
slug: opentofu
rank: 74
website: https://opentofu.org
description: Open-source, community-governed fork of Terraform under the Linux Foundation, compatible with existing providers and configurations.
tool_type: devops
pricing: free
open_source: true
license: MPL-2.0
github: opentofu/opentofu
logo: https://github.com/opentofu.png?size=96
docs_url: https://opentofu.org/docs
categories: [infrastructure-as-code]

tags: [iac, terraform-fork, hcl, linux-foundation, open-source]
platforms: [macos, linux, windows]
languages: [go, hcl]
language: go
features:
  - Drop-in replacement for Terraform up to the fork point
  - Native state and plan encryption
  - Works with the Terraform provider ecosystem
  - Governed by the Linux Foundation
install: |
  brew install opentofu
---

OpenTofu began in 2023 as a fork of Terraform's last open-source version after HashiCorp moved to the Business Source License. It is housed in the Linux Foundation, remains under MPL-2.0, and keeps the same HCL language, providers, and workflow, so most configurations work after swapping the binary.

It has started to add features of its own, such as built-in encryption for state and plan files, which users had requested for years. Many companies and vendors who wanted a truly open license backed the project.

The practical choice between OpenTofu and Terraform comes down to licensing comfort, specific features, and what your tooling supports. Check that your CI, registry, and policy tools work with it. Both can read the same providers for now, though they may diverge over time.
