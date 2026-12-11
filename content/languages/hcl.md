---
name: HCL
slug: hcl
rank: 60
description: HashiCorp Configuration Language, the declarative language behind Terraform for defining cloud infrastructure as code.
website: https://github.com/hashicorp/hcl
github: hashicorp/hcl
year: 2014
paradigm: [declarative, configuration]
typing: dynamic
compilation: interpreted
tags: [infrastructure, terraform, devops, cloud, iac, configuration]
---

HCL is designed to be readable by humans and parseable by machines, striking a balance between JSON's machine-friendliness and YAML's human-friendliness. It is the language of Terraform and Packer, where it describes cloud resources, providers, and modules. Its expression language, functions, and for-loops make it capable of non-trivial infrastructure logic.

HCL supports expressions, loops with `for_each`, and dynamic blocks, which are enough for most infrastructure descriptions. It is limited as a general language, which is deliberate. If you work with Terraform, OpenTofu, Vault, or Nomad, you will use HCL, and you can generate it from tools like Terragrunt.
