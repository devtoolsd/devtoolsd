---
name: SST
slug: sst
rank: 50
website: https://sst.dev
description: Framework for building full-stack apps on AWS and other clouds, defining infrastructure in TypeScript with a live local dev mode.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: anomalyco/sst
logo: https://github.com/anomalyco.png?size=96
docs_url: https://sst.dev/docs
categories: [infrastructure-as-code, cloud-platforms]

tags: [aws, typescript, serverless, iac, full-stack]
platforms: [macos, linux, windows]
languages: [typescript]
language: typescript
features:
  - Infrastructure defined in TypeScript
  - Components for functions, sites, databases, and queues
  - sst dev runs your code locally against real cloud resources
  - Built on Pulumi and Terraform providers
install: |
  curl -fsSL https://sst.dev/install | bash
---

SST is a toolkit for deploying applications to AWS, and increasingly other clouds, using TypeScript to describe both the app and its infrastructure. Components like a Next.js site, an API, a queue, or a database each expand into the correct underlying resources with sensible defaults.

Its `sst dev` command runs your functions locally while connected to real cloud resources, so you debug against actual services without a deploy on every change. The current version builds on Pulumi and Terraform providers.

It is an opinionated tool that works best when you commit to its way of structuring a project. The team behind it also created OpenCode. For serverless-leaning TypeScript teams on AWS, it removes a lot of YAML.
