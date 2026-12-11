---
name: Crossplane
slug: crossplane
rank: 44
website: https://www.crossplane.io
description: Kubernetes-based control plane framework for provisioning cloud infrastructure and building your own platform APIs.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: crossplane/crossplane
logo: https://github.com/crossplane.png?size=96
docs_url: https://docs.crossplane.io
categories: [infrastructure-as-code, kubernetes]

tags: [kubernetes, platform-engineering, cncf, control-plane, iac]
platforms: [linux]
languages: [go]
language: go
features:
  - Manage cloud resources as Kubernetes custom resources
  - Compositions combine resources into higher-level abstractions
  - Providers for AWS, Azure, Google Cloud, and more
  - Continuous reconciliation instead of one-time apply
install: |
  helm install crossplane crossplane-stable/crossplane -n crossplane-system --create-namespace
---

Crossplane extends Kubernetes so that a database or a bucket becomes another API object. Platform teams define compositions that hide the cloud details, such as a `PostgreSQLInstance` that expands to the right network, subnet, and database resources, and developers request one through YAML.

Because controllers reconcile continuously, drift gets corrected automatically, unlike a Terraform run that only acts when you invoke it. It is a CNCF project and a common choice in platform engineering.

It requires a Kubernetes cluster as the control plane and a good understanding of its composition model, which is a steep investment. For teams who simply want to provision resources, Terraform is simpler. Crossplane shines when you are building an internal developer platform.
