---
name: LocalStack
slug: localstack
rank: 60
website: https://www.localstack.cloud
description: Local emulator for AWS services, letting you develop and test cloud applications without touching a real account.
tool_type: devops
pricing: freemium
open_source: true
github: localstack/localstack
logo: https://github.com/localstack.png?size=96
docs_url: https://docs.localstack.cloud
categories: [cloud-platforms, testing]

tags: [aws, emulator, testing, docker, local]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Emulates S3, SQS, Lambda, DynamoDB, and many more services
  - Runs in a single Docker container
  - Works with AWS CLI, SDKs, and Terraform
  - Useful for CI integration tests
install: |
  pip install localstack
  localstack start
---

LocalStack runs a fake AWS on your machine. Point the AWS CLI, an SDK, or Terraform at its endpoint and your S3 buckets, queues, and Lambda functions appear locally, for free and with no network round trip. It is ideal for integration tests in CI, where creating real resources is slow and costly.

Coverage of the long tail of AWS services varies, and some behaviors differ from the real thing, particularly around IAM and edge cases. Treat it as a fast feedback loop and still test against a real account before shipping.

Its licensing and which features are free have changed over time, so check the current terms for your use. For developers building on AWS, it can save considerable money and time.
