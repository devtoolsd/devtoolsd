---
name: Kamal
slug: kamal
rank: 50
website: https://kamal-deploy.org
description: Deploys containerized web apps to any server over SSH with zero downtime, built by 37signals as a simple alternative to Kubernetes.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: basecamp/kamal
logo: https://github.com/basecamp.png?size=96
docs_url: https://kamal-deploy.org/docs
categories: [ci-cd, paas-hosting]
tags: [deployment, docker, ssh, zero-downtime, rails]
platforms: [macos, linux]
company: 37signals
languages: [ruby]
language: ruby
features:
  - Builds and pushes images, then rolls them out over SSH
  - Zero-downtime deploys behind the kamal-proxy
  - Manages accessories like databases and Redis
  - Works on any VPS or bare metal
install: |
  gem install kamal
---

Kamal grew out of 37signals' move off the cloud. You describe your servers and image in one YAML file, run `kamal deploy`, and it pulls your container onto each host and swaps traffic over safely. Rails 8 includes it by default, but it is not tied to Rails.

It makes a few VPS machines a practical production environment, with little to learn beyond Docker. It does not provide autoscaling or a scheduler, so for large dynamic fleets, Kubernetes or a managed platform fits better.
