---
name: Flux
slug: flux
rank: 62
website: https://fluxcd.io
description: GitOps toolkit for Kubernetes that keeps clusters in sync with Git repositories, OCI artifacts, and Helm charts.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: fluxcd/flux2
logo: https://github.com/fluxcd.png?size=96
docs_url: https://fluxcd.io/flux
categories: [ci-cd, kubernetes]

tags: [gitops, kubernetes, cncf, helm, kustomize]
platforms: [linux, macos]
languages: [go]
language: go
features:
  - Controllers for Git, Helm, Kustomize, and image automation
  - Bootstrap command that installs itself from a repo
  - Notifications and health checks
  - CNCF graduated project
install: |
  brew install fluxcd/tap/flux
  flux bootstrap github --owner=<org> --repository=<repo> --path=clusters/prod
---

Flux is a set of Kubernetes controllers that pull configuration from Git, Helm repositories, or OCI registries and apply it to a cluster. Its modular design lets you use only the pieces you need, and the `flux` CLI bootstraps everything by committing its own manifests to your repo.

It is a CNCF graduated project and is used inside many cloud products. Weaveworks, the company that created it, shut down in 2024, but the project continued under the foundation with active maintainers from several companies.

Flux has no built-in dashboard in the way Argo CD does, though community UIs exist. It suits platform teams who like composable building blocks and command-line workflows. Evaluate both with a small cluster before standardizing.
