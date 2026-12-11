---
name: nginx
slug: nginx
rank: 92
website: https://nginx.org
description: High-performance web server, reverse proxy, and load balancer that serves a large share of the internet.
tool_type: devops
pricing: free
open_source: true
license: BSD-2-Clause
github: nginx/nginx
logo: https://github.com/nginx.png?size=96
docs_url: https://nginx.org/en/docs
categories: [networking]

tags: [web-server, reverse-proxy, load-balancer, http, c]
platforms: [linux, macos, windows]
languages: [c]
language: c
features:
  - Event-driven architecture handles many connections cheaply
  - Reverse proxy, load balancing, and caching
  - TLS termination and HTTP/2 and HTTP/3
  - Huge ecosystem of modules and documentation
install: |
  brew install nginx
---

Igor Sysoev started nginx in 2004 to solve the C10K problem, serving ten thousand concurrent connections on one machine, and its event-driven design did exactly that. It became the default front door for web applications: terminate TLS, serve static files, cache responses, and proxy to application servers.

Its configuration language is powerful and has quirks that trip up newcomers, such as how `location` blocks are matched and how `if` behaves. Because it is so common, answers to nearly every problem exist online.

For simple setups Caddy is easier, and in Kubernetes you may use ingress controllers built on nginx or Envoy. Learning nginx remains a core operations skill.
