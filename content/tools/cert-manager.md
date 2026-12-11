---
name: cert-manager
slug: cert-manager
rank: 58
website: https://cert-manager.io
description: Kubernetes add-on that automates issuing and renewing TLS certificates from Let's Encrypt, Vault, and other issuers.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: cert-manager/cert-manager
logo: https://github.com/cert-manager.png?size=96
docs_url: https://cert-manager.io/docs
categories: [kubernetes, security]
tags: [tls, certificates, kubernetes, acme, cncf]
platforms: [linux]
languages: [go]
language: go
features:
  - Certificate resources with automatic renewal
  - ACME issuers including Let's Encrypt
  - Works with Ingress and Gateway API
  - Supports Vault, Venafi, and private CAs
install: |
  helm install cert-manager jetstack/cert-manager --namespace cert-manager --create-namespace --set crds.enabled=true
---

cert-manager turns certificates into Kubernetes resources. Annotate an Ingress or create a Certificate, and it requests a certificate from Let's Encrypt, stores it as a secret, and renews it before it expires.

It is part of nearly every cluster that serves HTTPS, and a graduated CNCF project. DNS challenge setups for wildcards need provider credentials, so follow the least-privilege guidance in its docs.
