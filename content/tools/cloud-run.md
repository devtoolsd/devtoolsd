---
name: Google Cloud Run
slug: cloud-run
rank: 62
website: https://cloud.google.com/run
description: Serverless platform that runs any container, scales to zero, and bills by request time.
tool_type: cloud
pricing: paid
open_source: false
docs_url: https://cloud.google.com/run/docs
categories: [cloud-platforms]

tags: [serverless, containers, gcp, knative, autoscaling]
platforms: [web]
company: Google
features:
  - Deploy any container that listens on a port
  - Scales to zero and back up automatically
  - Services, jobs, and GPU support
  - Source deploys that build for you
---

Cloud Run takes a container image and gives you an HTTPS endpoint that scales with traffic, including down to zero when nobody is calling. Because it runs standard containers, there is no special runtime to learn, and moving to or from other platforms is easy.

It supports long-running requests, background jobs, and GPUs, and can build from source without a Dockerfile. Pricing is based on CPU and memory time used.

It is often called the best middle ground between Kubernetes and functions. Cold starts exist but are manageable with minimum instances. If your app is stateless and containerized, it is hard to find a simpler way to run it on a major cloud.
