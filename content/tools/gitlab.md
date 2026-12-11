---
name: GitLab
slug: gitlab
rank: 86
website: https://about.gitlab.com
description: Single DevOps platform combining Git hosting, CI/CD, issue tracking, and security scanning, available as SaaS or self-managed.
tool_type: platform
pricing: freemium
open_source: true
license: MIT (Community Edition)
docs_url: https://docs.gitlab.com
categories: [version-control, ci-cd]

tags: [git, devops, ci-cd, self-hosted, security, merge-requests]
platforms: [web, linux]
company: GitLab
languages: [ruby, go]
language: ruby
features:
  - Merge requests with built-in review tools
  - CI/CD pipelines defined in .gitlab-ci.yml
  - Container and package registries
  - Security scanning, dependency checks, and compliance features
  - Self-managed installs or gitlab.com
---

GitLab bundles the whole delivery pipeline into one application. Repositories, merge requests, CI/CD, registries, issue boards, and security scanning share a single interface and a single permission model. That integration is its main argument, and it appeals to organizations that would rather run one system than glue five together.

Its CI is one of the best-regarded around. A `.gitlab-ci.yml` file defines stages and jobs, runners execute them anywhere you like, and features such as environments, review apps, and child pipelines are first-class. Self-managed installs are popular in regulated industries.

The Community Edition is open source and the paid tiers add enterprise features, a model known as open core. The application is large and can be resource-hungry to host yourself. If you only want Git hosting, a lighter forge may be enough.
