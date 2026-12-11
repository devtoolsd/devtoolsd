---
name: DevOps Engineer
slug: devops-engineer
rank: 84
description: Learn the tools and practices behind reliable delivery, from Git and containers to Kubernetes, infrastructure as code, and monitoring.
language: go
level: intermediate
duration: "~6 months"
tags: [devops, kubernetes, terraform, ci-cd, monitoring]
steps:
  - type: course
    slug: missing-semester
    note: Shell, scripting, and debugging fundamentals.
  - type: tool
    slug: git
    note: Branching, rebasing, and recovering from mistakes.
  - type: tool
    slug: docker
    note: Containers are the unit of deployment for most teams.
  - type: tool
    slug: github-actions
    note: Build a CI pipeline that tests and publishes your images.
  - type: tool
    slug: terraform
    note: Provision infrastructure from code, and compare OpenTofu.
  - type: tool
    slug: kubernetes
    note: Understand pods, deployments, services, and why people find it hard.
  - type: tool
    slug: helm
    note: Package and install applications on a cluster.
  - type: tool
    slug: argo-cd
    note: GitOps delivery that keeps the cluster in sync with Git.
  - type: tool
    slug: prometheus
    note: Metrics and alerts for services you run.
  - type: tool
    slug: grafana
    note: Dashboards that people will actually check.
  - type: book
    slug: site-reliability-engineering
    note: Learn SLOs, error budgets, and blameless incident handling.
---

DevOps is partly tools and partly a way of working, and this path covers both. You begin with the command line and Git, then containers and CI, and only then Kubernetes and infrastructure as code, so each layer rests on something you understand.

Practice by deploying a real application end to end: build in CI, push an image, provision a small cluster with Terraform, deploy with GitOps, and watch it with Prometheus and Grafana. Break it on purpose and fix it.

Reliability reading matters as much as tooling. The SRE book gives you the vocabulary for conversations about uptime, risk, and how to respond when things go wrong.
