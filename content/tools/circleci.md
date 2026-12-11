---
name: CircleCI
slug: circleci
rank: 60
website: https://circleci.com
description: Hosted CI/CD service known for fast builds, a flexible config format, and reusable packages called orbs.
tool_type: devops
pricing: freemium
open_source: false
docs_url: https://circleci.com/docs
categories: [ci-cd]

tags: [ci, cd, cloud, docker, orbs]
platforms: [web]
company: CircleCI
features:
  - Pipelines configured in .circleci/config.yml
  - Orbs bundle common integrations
  - Docker, Linux, macOS, and GPU executors
  - Test splitting and caching to speed builds
  - Self-hosted runners
---

CircleCI was one of the first popular hosted CI services and built a loyal following with fast builds and a clear configuration model. You describe jobs and workflows in YAML, pick an executor such as a Docker image or a macOS VM, and use orbs to share common setups like deploying to AWS.

Test splitting and caching features help large suites run in parallel, and self-hosted runners cover private infrastructure.

Its market share has shrunk as GitHub Actions bundled CI into the code host, and a 2023 security incident led many customers to rotate secrets. It remains capable and has particular strengths in performance tuning, and teams already using it have little reason to leave without a specific need.
