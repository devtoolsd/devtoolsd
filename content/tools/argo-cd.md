---
name: Argo CD
slug: argo-cd
rank: 80
website: https://argo-cd.readthedocs.io
description: Declarative GitOps continuous delivery tool for Kubernetes that syncs cluster state to what is in Git.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: argoproj/argo-cd
logo: https://github.com/argoproj.png?size=96
docs_url: https://argo-cd.readthedocs.io
categories: [ci-cd, kubernetes]

tags: [gitops, kubernetes, cncf, deployment, helm]
platforms: [linux]
languages: [go]
language: go
features:
  - Continuously compares live cluster state with Git
  - Supports plain manifests, Helm, Kustomize, and more
  - Web UI showing application health and diffs
  - Multi-cluster management
  - CNCF graduated project
install: |
  kubectl create namespace argocd
  kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
---

Argo CD implements the GitOps idea: Git is the source of truth, and a controller in the cluster makes reality match it. You point an Application resource at a repository path, and Argo CD applies the manifests, watches for drift, and shows a diff in a web UI when someone changes something by hand.

It handles plain YAML, Helm charts, and Kustomize overlays, and can manage many clusters from one place. Rollbacks are just Git reverts, which is easy to explain and audit.

It is a Kubernetes-only tool, and there is a learning curve around its own concepts, such as projects, app-of-apps, and ApplicationSets. Flux covers similar ground with a more modular, CLI-centered design. Argo CD tends to win people over with its UI.
