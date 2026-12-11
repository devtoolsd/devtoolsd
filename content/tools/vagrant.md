---
name: Vagrant
slug: vagrant
rank: 40
website: https://developer.hashicorp.com/vagrant
description: Tool for building and managing reproducible virtual machine environments, once the standard for local development setups.
tool_type: devops
pricing: free
open_source: false
license: BUSL-1.1
github: hashicorp/vagrant
logo: https://github.com/hashicorp.png?size=96
docs_url: https://developer.hashicorp.com/vagrant/docs
categories: [dev-environments]
tags: [virtual-machines, virtualbox, reproducible, hashicorp, legacy]
platforms: [macos, linux, windows]
company: HashiCorp
languages: [ruby]
language: ruby
features:
  - Vagrantfile describes a VM and its provisioning
  - Providers for VirtualBox, VMware, and others
  - Synced folders and port forwarding
  - Boxes shared through a public catalog
---

Vagrant gave developers a repeatable way to spin up a Linux VM that matched production: write a Vagrantfile, run `vagrant up`, and get a configured machine. It dominated development environments in the early 2010s.

Docker and dev containers took over most of that role, and HashiCorp moved Vagrant to the Business Source License in 2023. It still helps for testing configuration management and anything that needs a full VM.
