---
name: Upstash
slug: upstash
rank: 48
website: https://upstash.com
description: Serverless data platform offering Redis, Kafka, and a message queue with pay-per-request pricing and HTTP APIs for edge runtimes.
tool_type: database
pricing: freemium
open_source: false
docs_url: https://upstash.com/docs
categories: [databases, cloud-platforms]
tags: [redis, serverless, kafka, edge, queue]
platforms: [web]
company: Upstash
features:
  - Redis-compatible database with a REST API
  - QStash for scheduled and retried HTTP messages
  - Kafka and vector index offerings
  - Works from Cloudflare Workers and Vercel Edge
---

Upstash exists because serverless functions and edge runtimes cannot hold long-lived TCP connections to Redis. Its REST interface lets those environments read and write data, and pricing follows requests, so a small project costs almost nothing.

QStash adds scheduling and retries for HTTP calls, which replaces a job queue for many apps. Latency to a distant region can add up, so choose a region near your compute.
