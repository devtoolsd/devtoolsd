---
name: Kong Gateway
slug: kong-gateway
rank: 54
website: https://konghq.com/products/kong-gateway
description: Lightweight, extensible API gateway built on Nginx that handles authentication, rate limiting, and routing through plugins.
tool_type: api
pricing: freemium
open_source: true
license: Apache-2.0
github: Kong/kong
logo: https://github.com/Kong.png?size=96
docs_url: https://docs.konghq.com
categories: [api-tools, networking]

tags: [api-gateway, nginx, plugins, microservices, lua]
platforms: [linux, macos]
company: Kong
languages: [lua]
language: lua
features:
  - Plugins for auth, rate limiting, logging, and transformation
  - Declarative or database-backed configuration
  - Kubernetes Ingress controller
  - Enterprise edition with a manager UI
install: |
  docker run -p 8000:8000 -p 8001:8001 kong/kong-gateway
---

An API gateway sits in front of your services and takes care of cross-cutting concerns: authentication, rate limiting, request transformation, logging. Kong does that on top of Nginx and OpenResty, with a large collection of plugins you enable per route or globally.

Configuration can be declarative YAML or stored in a database, and a Kubernetes ingress controller lets it fit into cluster workflows. Enterprise features such as a management UI and advanced plugins require a paid license.

Cloud providers offer managed gateways, and Envoy-based options like Envoy Gateway compete. If you want an open-source, plugin-driven gateway that you can run anywhere, Kong remains one of the best-known choices.
