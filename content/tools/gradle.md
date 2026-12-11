---
name: Gradle
slug: gradle
rank: 80
website: https://gradle.org
description: Flexible build automation tool for JVM, Android, and multi-language projects, with a Kotlin or Groovy DSL and aggressive caching.
tool_type: build
pricing: freemium
open_source: true
license: Apache-2.0
github: gradle/gradle
logo: https://github.com/gradle.png?size=96
docs_url: https://docs.gradle.org
categories: [build-tools, package-managers]

tags: [java, kotlin, android, build, jvm, cache]
platforms: [windows, macos, linux]
company: Gradle
languages: [java, kotlin]
language: java
features:
  - Build scripts in Kotlin DSL or Groovy
  - Incremental builds and a build cache
  - The official build system for Android
  - Multi-project builds and version catalogs
install: |
  brew install gradle
---

Gradle gives you a programmable build. Scripts are written in Kotlin or Groovy, tasks form a graph, and the engine skips work whose inputs have not changed, including by reusing results from a shared build cache. It is the official build tool for Android and is common in Kotlin and large Java projects.

The flexibility means builds can become complex and surprising, and the daemon and configuration phase can feel slow on first use. The wrapper script, `gradlew`, pins the version so the project builds anywhere.

Version catalogs and convention plugins help keep large multi-module repositories tidy. If you do Android, you will use Gradle. For plain Java services, Maven is simpler, and the choice is often a matter of team habit.
