---
name: Boto3
slug: boto3
rank: 72
language: python
description: The official AWS SDK for Python, giving access to S3, DynamoDB, Lambda, and nearly every other AWS service from scripts and applications.
logo: https://github.com/boto.png?size=96
website: https://boto3.amazonaws.com/v1/documentation/api/latest/index.html
github: boto/boto3
year: 2015
pricing: free
open_source: true
license: Apache-2.0
library_type: http
tags: [aws, sdk, s3, cloud, python]
frameworks: [django, fastapi]
related_libraries: [requests]
---

Boto3 maps AWS APIs to Python clients and resources. It uses the same credential chain as the AWS CLI, so profiles, SSO, and roles work the same way.

Type stubs such as boto3-stubs make editors much more helpful. In tests, use moto or LocalStack instead of hitting real accounts.
