---
name: RabbitMQ
slug: rabbitmq
rank: 76
website: https://www.rabbitmq.com
description: Mature message broker implementing AMQP, with flexible routing, acknowledgments, and support for many protocols.
tool_type: messaging
pricing: free
open_source: true
license: MPL-2.0
github: rabbitmq/rabbitmq-server
logo: https://github.com/rabbitmq.png?size=96
docs_url: https://www.rabbitmq.com/docs
categories: [message-queues]

tags: [message-broker, amqp, queues, erlang, routing]
platforms: [linux, macos, windows]
languages: [erlang]
language: erlang
features:
  - Exchanges, queues, and bindings for flexible routing
  - Acknowledgments, retries, and dead-letter queues
  - Quorum queues and streams
  - AMQP, MQTT, and STOMP support
  - Management UI
install: |
  docker run -p 5672:5672 -p 15672:15672 rabbitmq:management
---

RabbitMQ is the classic message broker for background jobs and service communication. Producers send to exchanges that route messages to queues based on rules, workers acknowledge messages when done, and failures can be retried or parked in dead-letter queues. The management UI makes it easy to inspect what is happening.

It is written in Erlang, which gives it good reliability characteristics, and it supports several protocols beyond AMQP. Quorum queues and streams added stronger durability and Kafka-style replay.

Compared with Kafka it is better for task queues and complex routing and worse at huge throughput with long retention. Many Celery, Sidekiq-alternative, and microservice setups rely on it. If you just need a simple job queue, Redis-based tools may be lighter.
