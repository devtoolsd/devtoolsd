---
name: Amazon DynamoDB
slug: dynamodb
rank: 76
website: https://aws.amazon.com/dynamodb
description: Fully managed serverless key-value and document database from AWS with single-digit-millisecond performance at any scale.
tool_type: database
pricing: paid
open_source: false
docs_url: https://docs.aws.amazon.com/dynamodb
categories: [databases]

tags: [nosql, key-value, serverless, aws, managed]
platforms: [web]
company: Amazon
features:
  - On-demand capacity or provisioned throughput
  - Global tables for multi-region replication
  - Streams that trigger Lambda functions
  - DynamoDB Local for development
---

DynamoDB takes away every server decision: you create a table, and AWS handles partitioning, replication, and scaling. Latency stays in single-digit milliseconds whether you have a thousand items or a billion, which is why it sits behind much of Amazon's own infrastructure.

The catch is that you design the table around your access patterns up front. Queries work on partition and sort keys and secondary indexes, so ad-hoc questions are hard. The single-table design style is powerful and polarizing.

Costs depend on read and write units, so a poorly modeled table gets expensive. It pairs naturally with Lambda and other serverless pieces. If your access patterns are known and stable, it can run for years without attention.
