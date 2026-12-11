---
name: Snyk
slug: snyk
rank: 70
website: https://snyk.io
description: Developer-focused security platform that finds vulnerabilities in dependencies, code, containers, and infrastructure as code.
tool_type: security
pricing: freemium
open_source: false
github: snyk/cli
logo: https://github.com/snyk.png?size=96
docs_url: https://docs.snyk.io
categories: [security, package-managers]

tags: [sca, sast, containers, iac, vulnerabilities]
platforms: [web, macos, linux, windows]
company: Snyk
features:
  - Dependency scanning with fix pull requests
  - Static code analysis
  - Container and Kubernetes scanning
  - IDE plugins and CI integrations
install: |
  npm install -g snyk
---

Snyk scans the things developers ship: open-source dependencies, your own code, container images, and infrastructure as code. It reports known vulnerabilities, tells you which can actually be reached, and opens pull requests that upgrade to a safe version.

IDE plugins and CI integrations put results where developers already work, which is a big reason for its adoption in companies trying to shift security earlier in the process.

The free tier limits the number of tests per month, and findings can be noisy without tuning. Dependabot and Trivy offer open and free options for parts of the same job. Snyk makes sense when you want a single dashboard and policy across many repositories.
