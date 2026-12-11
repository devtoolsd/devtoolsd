---
name: Puma
slug: puma
rank: 62
language: ruby
description: Fast, multi-threaded HTTP server for Ruby and Rack applications and the default server for Rails.
logo: https://github.com/puma.png?size=96
website: https://puma.io
github: puma/puma
year: 2011
pricing: free
open_source: true
license: BSD-3-Clause
library_type: http
tags: [server, rack, rails, threads, http]
frameworks: [rails, sinatra]
related_libraries: [sidekiq]
---

Puma uses threads and optional worker processes to handle many requests concurrently. Rails generates apps configured for it, and it works well behind Nginx or Caddy.

Tuning worker and thread counts to your CPU and database pool matters for performance. Falcon is an alternative for async workloads.
