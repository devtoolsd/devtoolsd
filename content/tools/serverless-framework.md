---
name: Serverless Framework
slug: serverless-framework
rank: 56
website: https://www.serverless.com
description: Long-running framework for building and deploying serverless applications on AWS and other clouds from a serverless.yml file.
tool_type: devops
pricing: freemium
open_source: false
github: serverless/serverless
logo: https://github.com/serverless.png?size=96
docs_url: https://www.serverless.com/framework/docs
categories: [infrastructure-as-code, cloud-platforms]
tags: [serverless, aws-lambda, deployment, iac, plugins]
platforms: [macos, linux, windows]
company: Serverless Inc.
languages: [javascript]
language: javascript
features:
  - Describe functions, events, and resources in YAML
  - Plugin ecosystem for many workflows
  - Local invoke and offline emulation through plugins
  - Packages and deploys through CloudFormation
install: |
  npm install -g serverless
---

Serverless Framework popularized the idea of describing functions and their triggers in one file and deploying them with a command. For years it was the standard way to ship Lambda functions, with a large plugin catalog.

Version 4 changed the licensing model, requiring a login and a paid plan for larger organizations, which pushed some teams toward SST, AWS SAM, or the CDK. Existing projects still run well, so decide whether the license terms suit you.
