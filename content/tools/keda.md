---
name: KEDA
slug: keda
rank: 38
website: https://keda.sh
description: Kubernetes event-driven autoscaler that scales workloads from zero based on queue length, streams, schedules, and many other triggers.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: kedacore/keda
logo: https://github.com/kedacore.png?size=96
docs_url: https://keda.sh/docs
categories: [kubernetes]
tags: [autoscaling, kubernetes, event-driven, cncf, serverless]
platforms: [linux]
languages: [go]
language: go
features:
  - ScaledObject resources attach triggers to deployments
  - Scales to zero and back
  - Scalers for Kafka, RabbitMQ, SQS, Prometheus, and more
  - Works alongside the horizontal pod autoscaler
install: |
  helm install keda kedacore/keda --namespace keda --create-namespace
---

The built-in autoscaler reacts to CPU and memory, which does not fit queue workers well. KEDA reads the number of messages waiting, or any metric you point it at, and scales your deployment up or down, including down to zero pods when idle.

It is a graduated CNCF project and a staple for event-driven architectures on Kubernetes. Make sure that your workers handle shutdown gracefully so scaling down does not drop messages.
