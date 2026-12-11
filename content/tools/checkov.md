---
name: Checkov
slug: checkov
rank: 44
website: https://www.checkov.io
description: Static analysis tool for infrastructure as code that scans Terraform, CloudFormation, Kubernetes, and Dockerfiles for misconfigurations.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: bridgecrewio/checkov
logo: https://github.com/bridgecrewio.png?size=96
docs_url: https://www.checkov.io/1.Welcome/What%20is%20Checkov.html
categories: [security, infrastructure-as-code]
tags: [iac, scanning, terraform, kubernetes, compliance]
platforms: [linux, macos, windows]
company: Palo Alto Networks
languages: [python]
language: python
features:
  - Hundreds of built-in policies
  - Scans Terraform plans, Helm charts, and more
  - Custom policies in Python or YAML
  - Outputs for CI systems and SARIF
install: |
  pip install checkov
---

Checkov reads infrastructure files and flags problems like public S3 buckets, unencrypted disks, and containers running as root before you deploy. It runs in CI or in a pre-commit hook and maps findings to compliance frameworks.

Palo Alto Networks owns it through its Prisma Cloud business. Trivy also scans IaC, so many teams pick one. Expect some noise and suppress rules that do not fit your setup, with documented reasons.
