---
name: Coder
slug: coder
rank: 40
website: https://coder.com
description: Self-hosted platform for provisioning cloud development environments with Terraform templates, for people and for AI agents.
tool_type: devops
pricing: freemium
open_source: true
license: AGPL-3.0
github: coder/coder
logo: https://github.com/coder.png?size=96
docs_url: https://coder.com/docs
categories: [dev-environments]

tags: [cloud-development, terraform, self-hosted, remote, workspaces]
platforms: [linux]
languages: [go]
language: go
features:
  - Workspaces defined by Terraform templates
  - Connect with VS Code, JetBrains, SSH, or the browser
  - Runs on your own Kubernetes or cloud accounts
  - Access control and audit for enterprises
install: |
  curl -L https://coder.com/install.sh | sh
---

Coder lets an organization run its own version of Codespaces. Platform teams write Terraform templates describing a workspace, whether that is a VM, a Kubernetes pod, or a GPU machine, and developers launch one with a click or a command. Code and credentials stay on your infrastructure.

People connect with VS Code, JetBrains Gateway, SSH, or the browser, and the product has grown features aimed at running coding agents in isolated workspaces.

It is a serious platform to operate and best suited to companies that cannot let source code leave their network, or that have big monorepos and heavy build environments. A small team is usually better served by dev containers on laptops.
