---
name: AWS CLI
slug: aws-cli
rank: 66
website: https://aws.amazon.com/cli
description: Official command-line interface for managing AWS services, with profiles, SSO login, and output formats suited to scripting.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0
github: aws/aws-cli
logo: https://github.com/aws.png?size=96
docs_url: https://docs.aws.amazon.com/cli
categories: [cloud-platforms, cli-utilities]
tags: [aws, cli, automation, sso, scripting]
platforms: [macos, linux, windows]
company: Amazon
languages: [python]
language: python
features:
  - Commands for every AWS service
  - Named profiles and IAM Identity Center login
  - JSON, YAML, and table output with JMESPath queries
  - Shell completion and auto-prompt mode
install: |
  brew install awscli
---

The AWS CLI turns the console into scripts. `aws s3 sync`, `aws ec2 describe-instances`, and thousands of other commands map directly to the underlying APIs, with a `--query` flag for filtering JSON output.

Use `aws configure sso` instead of long-lived access keys whenever you can, and keep profiles organized by account. For anything beyond one-off tasks, infrastructure-as-code tools are safer than shell scripts.
