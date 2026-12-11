---
name: NATS
slug: nats
rank: 58
website: https://nats.io
description: Lightweight, high-performance messaging system for microservices and edge, with JetStream adding persistence and streaming.
tool_type: messaging
pricing: free
open_source: true
license: Apache-2.0
github: nats-io/nats-server
logo: https://github.com/nats-io.png?size=96
docs_url: https://docs.nats.io
categories: [message-queues]

tags: [messaging, pubsub, request-reply, jetstream, go, cncf]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Publish-subscribe, request-reply, and queue groups
  - JetStream for persistence, replay, and key-value storage
  - Tiny single binary with fast startup
  - Clients for dozens of languages
install: |
  brew install nats-server
---

NATS is a small, fast messaging server that is pleasantly easy to run. The core gives you publish-subscribe, request-reply, and load-balanced queue groups over simple subjects. JetStream, added later, brings durable streams, consumers with replay, and a key-value store.

Because the server is a single Go binary with tiny resource needs, it works well at the edge, in Kubernetes, and in embedded setups. Clusters and superclusters extend it across regions.

It lacks Kafka's ecosystem for data integration and RabbitMQ's rich routing, so choose it for simple, fast service-to-service messaging. A CNCF project, it has had some governance debate over its trademark, which has since been resolved, but it is worth following.
