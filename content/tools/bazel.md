---
name: Bazel
slug: bazel
rank: 66
website: https://bazel.build
description: Google's build and test system for large, multi-language monorepos, built around hermetic, reproducible, cacheable builds.
tool_type: build
pricing: free
open_source: true
license: Apache-2.0
github: bazelbuild/bazel
logo: https://github.com/bazelbuild.png?size=96
docs_url: https://bazel.build/docs
categories: [build-tools]

tags: [build, monorepo, hermetic, google, starlark]
platforms: [linux, macos, windows]
company: Google
languages: [java]
language: java
features:
  - Hermetic builds with explicit dependencies
  - Remote caching and remote execution
  - Rules for Java, C++, Go, Python, and many more
  - Starlark language for build definitions
install: |
  brew install bazelisk
---

Bazel is the open-source version of Google's internal build system. It requires you to declare every dependency explicitly, which makes builds hermetic and lets it cache and parallelize aggressively, including across a remote cluster. In giant monorepos with many languages, that discipline is what keeps build times bounded.

The cost is up-front investment. You write BUILD files, learn Starlark, and sometimes adapt third-party code to fit. Tooling support for some ecosystems lags native tools like Gradle or Cargo.

Most small teams do not need it. Companies with huge codebases, such as those mixing C++, Java, Go, and TypeScript, often find nothing else matches its guarantees. Use Bazelisk to manage versions.
