---
name: Trivy
slug: trivy
rank: 76
website: https://trivy.dev
description: Open-source scanner for vulnerabilities, misconfigurations, secrets, and licenses in containers, repositories, and Kubernetes.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: aquasecurity/trivy
logo: https://github.com/aquasecurity.png?size=96
docs_url: https://trivy.dev/docs/latest/
categories: [security, containers]

tags: [vulnerabilities, sbom, containers, iac, scanner]
platforms: [linux, macos, windows]
company: Aqua Security
languages: [go]
language: go
features:
  - Scans images, filesystems, Git repos, and clusters
  - Detects OS and language package vulnerabilities
  - Finds IaC misconfigurations and exposed secrets
  - Generates SBOMs
install: |
  brew install trivy
---

Trivy is a single binary that checks lots of things for known problems. Point it at a container image and it lists vulnerable packages, point it at a Terraform directory and it flags risky settings, point it at a repo and it looks for leaked secrets. It also produces SBOMs for compliance.

It is easy to add to CI, with exit codes that fail a pipeline on severe findings, and many registries and platforms use it under the hood.

Vulnerability databases create noise, and a base image with hundreds of low-severity findings is common. Prioritize fixable and reachable issues, and rebuild images regularly. Treat any security tool you install in CI as part of your supply chain too, and pin its version.
