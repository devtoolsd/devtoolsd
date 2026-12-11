---
name: Traefik
slug: traefik
rank: 76
website: https://traefik.io/traefik
description: Cloud-native reverse proxy and load balancer that configures itself from Docker labels and Kubernetes resources.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: traefik/traefik
logo: https://github.com/traefik.png?size=96
docs_url: https://doc.traefik.io/traefik
categories: [networking]

tags: [reverse-proxy, load-balancer, docker, kubernetes, lets-encrypt]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Auto-discovers services from Docker and Kubernetes
  - Automatic HTTPS with Let's Encrypt
  - Middlewares for auth, rate limits, and redirects
  - Dashboard and metrics
install: |
  docker run -d -p 80:80 -p 8080:8080 -v /var/run/docker.sock:/var/run/docker.sock traefik:v3 --api.insecure=true --providers.docker
---

Traefik listens for changes in your infrastructure and updates its routes without a restart. Add a few labels to a Docker container, or create an Ingress or Gateway API resource in Kubernetes, and traffic starts flowing, complete with a Let's Encrypt certificate. For a homelab or a small cluster, that automation is a big convenience.

Middlewares handle authentication, rate limiting, header changes, and redirects, and a dashboard shows what is configured.

Its dynamic, label-based configuration is harder to reason about than a static Nginx file, and misconfiguration can expose services by accident. Be deliberate about which containers are exposed. Caddy is a simpler alternative when you only need a few sites.
