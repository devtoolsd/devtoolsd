---
name: System Design
slug: system-design
rank: 80
description: Reason about scalable, reliable systems, from storage engines and caches to queues, consistency, and failure.
language: java
level: advanced
duration: "~6 months"
tags: [architecture, distributed-systems, scalability, databases]
steps:
  - type: book
    slug: designing-data-intensive-applications
    note: The central text. Read it slowly and revisit chapters.
  - type: resource
    slug: system-design-primer
    note: Worked examples and interview style exercises.
  - type: tool
    slug: redis
    note: Understand caching patterns and their failure modes.
  - type: tool
    slug: apache-kafka
    note: Learn event logs, partitions, and consumer groups.
  - type: book
    slug: database-internals
    note: Go below SQL to storage engines and consensus.
  - type: book
    slug: release-it
    note: Patterns for surviving production failures.
  - type: resource
    slug: c4-model
    note: A clear way to draw architecture.
  - type: resource
    slug: adr
    note: Record the reasoning behind decisions.
---

System design is the skill of making trade-offs explicit. You will rarely get a perfect answer, but you can learn to ask the right questions about load, data, consistency, and failure before choosing technology.

Alternate reading with practice. Pick a familiar product, sketch how it would work at ten times the scale, and identify what breaks first. Write the reasoning down in a decision record and compare it with real engineering blogs.

Experience matters most. If you can, volunteer for on-call or incident reviews, since seeing real failures teaches lessons no book can.
