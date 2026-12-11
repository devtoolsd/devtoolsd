---
name: Terraform
slug: terraform
rank: 92
website: https://developer.hashicorp.com/terraform
description: Infrastructure as code tool that provisions cloud resources from declarative HCL files, with a plan-then-apply workflow.
tool_type: devops
pricing: freemium
open_source: false
license: BUSL-1.1
github: hashicorp/terraform
logo: https://github.com/hashicorp.png?size=96
docs_url: https://developer.hashicorp.com/terraform/docs
categories: [infrastructure-as-code]

tags: [iac, hcl, cloud, provisioning, hashicorp]
platforms: [macos, linux, windows]
company: HashiCorp
languages: [go, hcl]
language: go
features:
  - HCL describes the desired infrastructure
  - terraform plan previews changes before apply
  - Thousands of providers for clouds and SaaS products
  - State file tracks what exists
  - Modules for reuse
install: |
  brew tap hashicorp/tap
  brew install hashicorp/tap/terraform
---

Terraform popularized infrastructure as code for the cloud era. You write HCL files that describe servers, networks, databases, and DNS records, run `terraform plan` to preview the changes, and `terraform apply` to make them real. A state file remembers what it created, and providers cover AWS, Azure, Google Cloud, Cloudflare, GitHub, and thousands of other services.

In 2023 HashiCorp changed the license from MPL to the Business Source License, which restricts competing commercial use. The community responded with the OpenTofu fork under the Linux Foundation, and IBM completed its acquisition of HashiCorp in 2025.

Terraform is still the most widely used tool in its class, with the largest module and provider ecosystem. Managing state safely, using remote backends with locking, and keeping modules small are the main lessons teams learn.
