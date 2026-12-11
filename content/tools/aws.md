---
name: Amazon Web Services
slug: aws
rank: 98
website: https://aws.amazon.com
description: The largest cloud platform, with hundreds of services spanning compute, storage, databases, networking, and machine learning.
tool_type: cloud
pricing: paid
open_source: false
docs_url: https://docs.aws.amazon.com
categories: [cloud-platforms]

tags: [cloud, ec2, s3, lambda, iaas, amazon]
platforms: [web]
company: Amazon
features:
  - Compute from EC2 virtual machines to Lambda functions and Fargate containers
  - S3 object storage, RDS and DynamoDB databases
  - Global regions and availability zones
  - IAM for fine-grained access control
  - Bedrock for hosted foundation models
---

AWS launched in 2006 and still holds the biggest share of the cloud market. Its catalog is enormous: virtual machines, object storage, managed databases, queues, serverless functions, container platforms, networking, analytics, and machine learning. If a cloud service exists, AWS probably sells a version of it.

That breadth is the draw and the burden. Pricing is intricate, the console can overwhelm, and IAM policies take time to learn. Beginners should learn a handful of core services such as EC2, S3, IAM, VPC, and Lambda before wandering.

Set billing alerts on day one and delete what you do not use. The free tier is useful for learning, but forgotten resources create surprise invoices. For small projects, simpler platforms such as Vercel, Fly.io, or DigitalOcean may be quicker.
