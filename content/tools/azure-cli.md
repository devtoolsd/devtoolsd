---
name: Azure CLI
slug: azure-cli
rank: 48
website: https://learn.microsoft.com/cli/azure
description: Microsoft's cross-platform command-line tool for creating and managing Azure resources, with an extension system and scripting support.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: Azure/azure-cli
logo: https://github.com/Azure.png?size=96
docs_url: https://learn.microsoft.com/cli/azure
categories: [cloud-platforms, cli-utilities]
tags: [azure, cli, automation, microsoft, scripting]
platforms: [macos, linux, windows]
company: Microsoft
languages: [python]
language: python
features:
  - az commands for resource groups, VMs, AKS, and more
  - Interactive login and service principals
  - Extensions for preview features
  - Output as JSON, table, or TSV with JMESPath
install: |
  brew install azure-cli
---

The `az` command is the quickest way to inspect and change Azure resources from a terminal or CI job. Commands follow a consistent group and verb pattern, so once you learn one area the rest feels familiar.

Azure Cloud Shell offers a browser terminal with it preinstalled. For repeatable environments, Bicep, Terraform, or Pulumi are better than long scripts, with the CLI handling glue tasks and quick checks.
