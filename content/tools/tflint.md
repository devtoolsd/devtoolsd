---
name: TFLint
slug: tflint
rank: 36
website: https://github.com/terraform-linters/tflint
description: Pluggable linter for Terraform that finds errors, deprecated syntax, and provider-specific mistakes before you run plan.
tool_type: devops
pricing: free
open_source: true
license: MPL-2.0
github: terraform-linters/tflint
logo: https://github.com/terraform-linters.png?size=96
docs_url: https://github.com/terraform-linters/tflint#readme
categories: [infrastructure-as-code, code-quality]
tags: [terraform, linter, opentofu, aws, static-analysis]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Checks for invalid instance types and deprecated arguments
  - Rulesets for AWS, Azure, and Google Cloud
  - Naming and structure rules
  - Works in CI and editors
install: |
  brew install tflint
---

`terraform validate` checks syntax, but it will not warn you that an instance type does not exist in your region. TFLint knows about provider rules, so it catches those mistakes early, along with unused variables and style issues.

It is quick to add to a pipeline. Combine it with Checkov or Trivy for security checks, and run `terraform plan` for the final word.
