---
name: Task
slug: task
rank: 48
website: https://taskfile.dev
description: Task runner and build tool written in Go that uses a Taskfile.yml, aimed as a simpler, cross-platform alternative to Make.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: go-task/task
logo: https://github.com/go-task.png?size=96
docs_url: https://taskfile.dev/docs/guide
categories: [build-tools]

tags: [task-runner, go, yaml, makefile-alternative]
platforms: [windows, macos, linux]
languages: [go]
language: go
features:
  - Tasks described in YAML
  - Includes, variables, and dependency tasks
  - Checksum or timestamp-based skipping of up-to-date work
  - Runs consistently on Windows, macOS, and Linux
install: |
  brew install go-task
---

Task reads a `Taskfile.yml` and runs the commands you define, with variables, includes, and dependencies between tasks. The syntax is YAML rather than a custom language, which many people find easier to read and edit.

It can skip tasks whose source files and checksums have not changed, so it covers some of what Make does for builds. It runs the same on Windows, which is a pain point for Make users.

If you prefer YAML and want something cross-platform, Task is a good pick. just has a more compact recipe syntax and is popular for similar reasons. Which you choose is mostly a matter of taste.
