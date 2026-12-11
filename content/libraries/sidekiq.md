---
name: Sidekiq
slug: sidekiq
rank: 70
language: ruby
description: Simple, efficient background job processing for Ruby using threads and Redis, with a web UI and optional paid features.
logo: https://github.com/sidekiq.png?size=96
website: https://sidekiq.org
github: sidekiq/sidekiq
year: 2012
pricing: freemium
open_source: true
license: LGPL-3.0
library_type: async
tags: [background-jobs, ruby, rails, redis, queue]
frameworks: [rails, sinatra]
related_libraries: []
---

Sidekiq runs your Ruby jobs on a pool of threads, pulling them from Redis, which makes it much lighter on memory than process-based workers. You write a class with a `perform` method, call `perform_async`, and a worker runs it later with automatic retries and a web dashboard for monitoring.

It is the de facto standard for background work in Rails applications, with a commercial Pro and Enterprise tier adding features like batches and rate limiting.

Jobs must be idempotent, since retries and duplicate delivery happen. Rails now ships Active Job with alternatives like Solid Queue, which uses the database and removes the Redis dependency. Sidekiq still wins on throughput and maturity.
