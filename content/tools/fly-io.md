---
name: Fly.io
slug: fly-io
rank: 66
website: https://fly.io
description: Platform that runs your containers as lightweight virtual machines close to users around the world.
tool_type: cloud
pricing: paid
open_source: false
github: superfly/flyctl
logo: https://github.com/superfly.png?size=96
docs_url: https://fly.io/docs
categories: [paas-hosting, cloud-platforms]

tags: [paas, containers, edge, firecracker, global]
platforms: [web]
company: Fly.io
features:
  - fly launch detects your app and deploys a container
  - Firecracker microVMs in many regions
  - Machines that stop when idle and start on demand
  - Built-in private networking and volumes
  - Managed Postgres options
install: |
  brew install flyctl
---

Fly.io lets you deploy a Docker image and have it run in data centers near your users. It uses Firecracker microVMs, so each instance is a real isolated machine, and Machines can stop when idle and start on the next request. The `fly launch` command inspects your repository, writes a config, and deploys.

It feels like Heroku with more control, and includes private networking, persistent volumes, and several regions. Developers like it for multi-region apps and for running small services cheaply.

Reliability has been a topic of complaint over the years, so test it against your uptime needs. Databases need care, since the platform's managed options have evolved. It is a good fit for developers comfortable with containers who want global reach without Kubernetes.
