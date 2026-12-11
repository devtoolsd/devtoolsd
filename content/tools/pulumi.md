---
name: Pulumi
slug: pulumi
rank: 72
website: https://www.pulumi.com
description: Infrastructure as code using general-purpose languages such as TypeScript, Python, Go, and C#.
tool_type: devops
pricing: freemium
open_source: true
license: Apache-2.0
github: pulumi/pulumi
logo: https://github.com/pulumi.png?size=96
docs_url: https://www.pulumi.com/docs
categories: [infrastructure-as-code]

tags: [iac, typescript, python, go, cloud, provisioning]
platforms: [macos, linux, windows]
languages: [go, typescript, python]
language: go
features:
  - Write infrastructure in familiar programming languages
  - Loops, functions, and packages instead of a custom DSL
  - Providers for all major clouds
  - Pulumi Cloud for state, secrets, and policy
install: |
  brew install pulumi
---

Pulumi lets you define infrastructure with the languages you already write. A TypeScript file can create a VPC, a Kubernetes cluster, and a database, using loops, conditionals, and your own helper functions. Unit tests and IDE autocompletion come for free.

State can be stored in Pulumi Cloud, which also handles secrets and policy, or in your own backend. It supports the major clouds and many SaaS providers, including through bridges to Terraform providers.

The flexibility is also the risk. Real code can hide complexity that a declarative file would expose, and teams must agree on conventions. If your organization has strong software engineers and a taste for abstraction, Pulumi is attractive. For people who like a plain declarative language, Terraform or OpenTofu is easier to review.
