---
name: Jenkins
slug: jenkins
rank: 78
website: https://www.jenkins.io
description: Veteran open-source automation server with a vast plugin ecosystem, used for CI/CD in organizations that need full control.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: jenkinsci/jenkins
logo: https://github.com/jenkinsci.png?size=96
docs_url: https://www.jenkins.io/doc
categories: [ci-cd]

tags: [ci, cd, automation, java, plugins, self-hosted]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Pipelines defined in a Jenkinsfile using Groovy
  - Roughly two thousand plugins for tools and integrations
  - Distributed builds with agents
  - Runs on your own infrastructure
install: |
  docker run -p 8080:8080 -p 50000:50000 jenkins/jenkins:lts
---

Jenkins began as Hudson in 2004 and became the default CI server of the 2010s. It is a Java application you run yourself, and its plugin system can integrate with practically any build tool, cloud, or notifier ever made. A Jenkinsfile written in Groovy describes the pipeline and lives next to your code.

That power has a price. Plugins vary in quality, upgrades can break things, and keeping a Jenkins instance healthy is a part-time job. Many teams have moved to hosted systems like GitHub Actions and GitLab CI to escape that maintenance.

It still has a place in companies with complex, long-lived pipelines, strict on-premise requirements, or large investments in existing jobs. If you inherit one, learn declarative pipelines and shared libraries, and manage configuration as code.
