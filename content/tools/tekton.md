---
name: Tekton
slug: tekton
rank: 40
website: https://tekton.dev
description: Kubernetes-native framework for building CI/CD pipelines out of reusable tasks, hosted by the CD Foundation.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: tektoncd/pipeline
logo: https://github.com/tektoncd.png?size=96
docs_url: https://tekton.dev/docs
categories: [ci-cd, kubernetes]

tags: [ci, cd, kubernetes, pipelines, cdf]
platforms: [linux]
languages: [go]
language: go
features:
  - Tasks and Pipelines defined as Kubernetes custom resources
  - Each step runs in a container
  - Reusable task catalog
  - Triggers for starting runs from events
install: |
  kubectl apply -f https://storage.googleapis.com/tekton-releases/pipeline/latest/release.yaml
---

Tekton gives you building blocks for CI/CD that run as Kubernetes resources. You define Tasks made of container steps, compose them into Pipelines, and the controller schedules each run as pods. Because everything is declarative, pipelines can be versioned and applied like any other manifest.

It is more of a toolkit than a product, so it appears underneath other systems such as OpenShift Pipelines. A catalog of ready-made tasks covers common jobs.

Writing raw Tekton YAML is verbose, and most teams do not choose it directly unless they are building a platform. If you just want builds to work, GitHub Actions or GitLab CI is simpler. Tekton fits organizations that want their CI to be Kubernetes-native and fully customizable.
