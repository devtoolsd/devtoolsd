---
name: Packer
slug: packer
rank: 46
website: https://developer.hashicorp.com/packer
description: Builds identical machine images for multiple platforms from a single configuration, useful for golden AMIs and VM templates.
tool_type: devops
pricing: free
open_source: false
license: BUSL-1.1
github: hashicorp/packer
logo: https://github.com/hashicorp.png?size=96
docs_url: https://developer.hashicorp.com/packer/docs
categories: [infrastructure-as-code]

tags: [images, ami, vm, automation, hashicorp]
platforms: [macos, linux, windows]
company: HashiCorp
languages: [go, hcl]
language: go
features:
  - HCL templates describe sources, provisioners, and post-processors
  - Builders for AWS, Azure, Google Cloud, VMware, and Docker
  - Runs shell scripts or Ansible during image builds
  - Reproducible images for immutable infrastructure
install: |
  brew install hashicorp/tap/packer
---

Packer takes a template and produces ready-to-boot machine images: an Amazon AMI, an Azure image, a VMware template, a Docker image. During the build it starts a temporary machine, runs provisioners such as shell scripts or Ansible, and saves the result.

Baking images ahead of time makes deployments faster and more consistent than configuring each server at boot, which is the core idea of immutable infrastructure.

Containers have replaced many of its use cases, though it remains important for virtual machines and cloud images. Like Terraform, it moved to the Business Source License in 2023, which may matter to some organizations.
