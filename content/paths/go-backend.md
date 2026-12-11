---
name: Go Backend Developer
slug: go-backend
rank: 72
description: Learn Go and build small, fast network services with a database, containers, and metrics.
language: go
level: beginner
duration: "~3 months"
tags: [go, backend, api, concurrency, microservices]
steps:
  - type: course
    slug: go-tour
    note: The official interactive introduction takes only a few hours.
  - type: book
    slug: go-programming-language
    note: Donovan and Kernighan explain the language and its idioms well.
  - type: framework
    slug: gin
    note: A popular HTTP framework, though the standard library alone is often enough.
  - type: tool
    slug: postgresql
    note: Pair Go with a relational database, using pgx or sqlc.
  - type: tool
    slug: docker
    note: Go's static binaries make tiny container images.
  - type: tool
    slug: prometheus
    note: Expose metrics from your service from day one.
---

Go's small language makes it quick to learn, and the real skill is writing simple, clear programs with goroutines and channels where they help. The tour and book give you the basics, and a first service teaches the rest.

Build an HTTP API with a database, add structured logging and metrics, and containerize it. Learn to read the standard library, which is where good Go style lives.

After this you could move on to Kubernetes, where much of the tooling is written in Go, or deepen your concurrency knowledge with the race detector and profiling tools.
