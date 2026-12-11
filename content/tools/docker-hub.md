---
name: Docker Hub
slug: docker-hub
rank: 62
website: https://hub.docker.com
description: The default public registry for container images, hosting official images and community repositories, with rate limits for anonymous pulls.
tool_type: platform
pricing: freemium
open_source: false
docs_url: https://docs.docker.com/docker-hub
categories: [containers]
tags: [registry, images, docker, official-images, containers]
platforms: [web]
company: Docker Inc.
features:
  - Official and verified publisher images
  - Automated builds and vulnerability scanning
  - Private repositories on paid plans
  - Pull rate limits for anonymous users
---

Docker Hub is where `docker pull postgres` comes from. Official images are maintained by Docker or upstream projects and are a good starting point for most services.

Rate limits on pulls can break CI pipelines, so authenticate or mirror images into your own registry. GitHub Container Registry, Amazon ECR, and Google Artifact Registry are common alternatives for private images.
