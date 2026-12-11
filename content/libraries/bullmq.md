---
name: BullMQ
slug: bullmq
rank: 56
language: typescript
description: Fast, robust job queue for Node.js backed by Redis, with delayed jobs, retries, rate limiting, and flows for parent and child tasks.
logo: https://github.com/taskforcesh.png?size=96
website: https://bullmq.io
github: taskforcesh/bullmq
year: 2018
pricing: free
open_source: true
license: MIT
library_type: async
tags: [queue, redis, jobs, background, nodejs]
frameworks: [nestjs, express]
related_libraries: [sidekiq]
---

BullMQ powers background work such as sending emails and processing uploads. Producers add jobs, workers pull them from Redis, and the library handles retries, priorities, and schedules.

It integrates with NestJS and has dashboards from third-party tools. Jobs should be idempotent, since retries can run them more than once.
