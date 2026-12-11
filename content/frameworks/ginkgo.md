---
name: Ginkgo
slug: ginkgo
rank: 34
language: go
description: Behavior-driven testing framework for Go with nested describe blocks, parallel specs, and the Gomega matcher library.
website: https://onsi.github.io/ginkgo
github: onsi/ginkgo
year: 2013
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [go, testing, bdd, gomega, kubernetes]
related_frameworks: [gin, echo]
features:
  - "Describe, Context, and It containers"
  - "Parallel execution and randomization"
  - "Gomega matchers for readable assertions"
  - "Used extensively in Kubernetes projects"
install:
  go: "go install github.com/onsi/ginkgo/v2/ginkgo@latest"
---

Ginkgo adds a hierarchical, spec-style layer on top of Go's testing package. Large test suites with shared setup are easier to organize, and many Kubernetes controllers use it.

Many Go developers prefer plain table-driven tests with the standard library. Ginkgo is better suited to integration and behavior tests with complex setup.
