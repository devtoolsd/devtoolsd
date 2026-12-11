---
name: Amazon SES
slug: amazon-ses
rank: 56
website: https://aws.amazon.com/ses
description: AWS's low-cost email sending service for transactional and marketing messages, with SMTP and API access.
tool_type: api
pricing: paid
open_source: false
docs_url: https://docs.aws.amazon.com/ses
categories: [api-tools, cloud-platforms]
tags: [email, aws, smtp, transactional, cheap]
platforms: [web]
company: Amazon
features:
  - Very low per-message pricing
  - SMTP interface and SDKs
  - Domain verification with DKIM
  - Event publishing to SNS and CloudWatch
---

SES is the cheapest way to send email at volume. It leaves most of the polish to you, so you set up domain authentication, handle bounces and complaints, and watch your reputation closely. New accounts start in a sandbox until AWS approves production access.

Many email platforms, including Resend, sit on top of it. If you already run on AWS and have the discipline to manage deliverability, the savings are real.
