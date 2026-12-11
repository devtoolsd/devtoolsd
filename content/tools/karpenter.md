---
name: Karpenter
slug: karpenter
rank: 46
website: https://karpenter.sh
description: Node provisioning and consolidation for Kubernetes that launches right-sized machines quickly in response to pending pods.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: kubernetes-sigs/karpenter
logo: https://github.com/kubernetes-sigs.png?size=96
docs_url: https://karpenter.sh/docs
categories: [kubernetes, cloud-platforms]
tags: [autoscaling, kubernetes, aws, cost, nodes]
platforms: [linux]
languages: [go]
language: go
features:
  - Launches nodes matched to pod requirements
  - Consolidates and removes underused nodes
  - Spot instance and mixed instance support
  - Provider for AWS, with others emerging
install: |
  helm install karpenter oci://public.ecr.aws/karpenter/karpenter --namespace kube-system
---

Karpenter replaced the older cluster autoscaler for many EKS users. When pods cannot be scheduled, it looks at what they need and requests a machine of exactly the right shape, often within a minute, then removes capacity when it is no longer needed.

That flexibility can cut cloud bills noticeably, especially with spot instances. It requires careful limits and disruption settings so that consolidation does not evict critical workloads at bad moments.
