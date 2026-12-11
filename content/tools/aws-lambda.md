---
name: AWS Lambda
slug: aws-lambda
rank: 78
website: https://aws.amazon.com/lambda
description: Serverless compute service that runs your code in response to events and bills by the millisecond.
tool_type: cloud
pricing: paid
open_source: false
docs_url: https://docs.aws.amazon.com/lambda
categories: [cloud-platforms]

tags: [serverless, functions, aws, events, faas]
platforms: [web]
company: Amazon
features:
  - Runtimes for Node.js, Python, Java, .NET, Go, and containers
  - Triggers from API Gateway, S3, SQS, EventBridge, and more
  - Scales from zero to thousands of concurrent executions
  - Pay for execution time, with a generous free tier
---

Lambda launched in 2014 and defined the function-as-a-service model. You upload code, connect a trigger such as an HTTP request, a queue message, or a file landing in S3, and AWS runs it on demand. No servers to patch, and you pay only while it executes.

It is excellent for event-driven glue, scheduled jobs, and spiky workloads. Cold starts, execution time limits, and the complexity of wiring many small functions together are the usual pain points.

Frameworks like SST, AWS SAM, and the Serverless Framework make deployment manageable. For steady, high-throughput services, containers on ECS or Fargate may be cheaper and easier to debug.
