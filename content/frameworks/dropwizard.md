---
name: Dropwizard
slug: dropwizard
rank: 38
language: java
description: Opinionated Java framework that packages Jetty, Jersey, Jackson, and metrics into a production-ready RESTful service toolkit.
logo: https://github.com/dropwizard.png?size=96
website: https://www.dropwizard.io
github: dropwizard/dropwizard
year: 2011
pricing: free
open_source: true
license: Apache-2.0
tool_type: web
tags: [java, rest, microservices, metrics, jersey]
related_frameworks: [spring-boot, micronaut, quarkus]
features:
  - "Embedded Jetty server and Jersey for REST"
  - "Health checks and metrics built in"
  - "Configuration with YAML"
  - "Fat JAR packaging"
install:
  maven: "io.dropwizard:dropwizard-core"
---

Dropwizard bundles proven libraries into a coherent way to build services, with operational features such as metrics and health checks available from the start. It was popular before Spring Boot dominated.

It is still maintained and used in companies with existing services. For greenfield work, many teams choose Spring Boot or Quarkus for broader ecosystems.
