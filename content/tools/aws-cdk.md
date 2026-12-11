---
name: AWS CDK
slug: aws-cdk
rank: 60
website: https://aws.amazon.com/cdk
description: Define AWS infrastructure in TypeScript, Python, Java, C#, or Go and synthesize it into CloudFormation.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: aws/aws-cdk
logo: https://github.com/aws.png?size=96
docs_url: https://docs.aws.amazon.com/cdk
categories: [infrastructure-as-code]

tags: [iac, aws, cloudformation, typescript, constructs]
platforms: [macos, linux, windows]
company: Amazon Web Services
languages: [typescript]
language: typescript
features:
  - Constructs offer high-level building blocks
  - Synthesizes CloudFormation templates
  - Supports TypeScript, Python, Java, C#, and Go
  - cdk diff and cdk deploy workflow
install: |
  npm install -g aws-cdk
---

The AWS Cloud Development Kit lets you write infrastructure in a programming language and compiles it to CloudFormation. Its constructs offer sensible defaults at different levels, so a single line can create a load-balanced Fargate service with the networking and permissions attached.

For teams that live entirely on AWS, that productivity is attractive, and it benefits from the same IDE help you get for application code.

You inherit CloudFormation's limits, including slow deployments and sometimes opaque failures. It only works with AWS, which matters if you plan to be multi-cloud. Terraform and Pulumi offer more cross-cloud flexibility.
