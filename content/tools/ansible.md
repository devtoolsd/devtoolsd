---
name: Ansible
slug: ansible
rank: 86
website: https://docs.ansible.com
description: Agentless automation tool that configures servers and deploys applications over SSH using YAML playbooks.
tool_type: devops
pricing: free
open_source: true
license: GPL-3.0-or-later
github: ansible/ansible
logo: https://github.com/ansible.png?size=96
docs_url: https://docs.ansible.com
categories: [infrastructure-as-code]

tags: [automation, configuration, yaml, ssh, red-hat, python]
platforms: [linux, macos]
company: Red Hat
languages: [python]
language: python
features:
  - No agent to install, uses SSH
  - Idempotent modules for packages, files, services, and cloud resources
  - Playbooks and roles written in YAML
  - Large collection of community content on Ansible Galaxy
install: |
  pip install ansible
---

Ansible connects to your machines over SSH and runs tasks described in YAML playbooks. Because there is no agent to install, you can start managing a server minutes after you can log in. Modules for packages, files, users, services, and cloud APIs are designed to be idempotent, meaning that running them twice leaves the system in the same state.

Roles and collections let you share automation, and the Galaxy site hosts thousands. It is often used for configuring fleets of VMs, patching, and orchestrating deployments across mixed environments.

For provisioning cloud resources, Terraform is a better fit, and many teams use both: Terraform to create servers, Ansible to configure them. Playbooks that grow large and clever become hard to maintain, so keep them simple and test with tools like Molecule.
