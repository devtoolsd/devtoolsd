---
name: Apache Maven
slug: maven
rank: 78
website: https://maven.apache.org
description: Build automation and dependency management tool for Java projects, driven by a declarative pom.xml.
tool_type: build
pricing: free
open_source: true
license: Apache-2.0
github: apache/maven
logo: https://github.com/apache.png?size=96
docs_url: https://maven.apache.org/guides
categories: [build-tools, package-managers]

tags: [java, build, dependencies, pom, jvm]
platforms: [windows, macos, linux]
languages: [java]
language: java
features:
  - Convention over configuration project layout
  - Lifecycle phases such as compile, test, package, and deploy
  - Dependency resolution from Maven Central
  - Large plugin ecosystem
install: |
  brew install maven
---

Maven standardized how Java projects are built. You describe your project in a `pom.xml`, follow the conventional directory layout, and run `mvn package`. Dependencies are fetched from Maven Central, a repository that most JVM languages and tools also use.

Its lifecycle model and plugin system mean builds look similar across companies, which is a benefit when joining a new team. IDEs support it deeply.

The XML can get verbose, and customizing the build means writing or finding a plugin. Gradle offers a more flexible, faster alternative that dominates Android. Maven's predictability keeps it popular in enterprise Java, and its repository format underpins nearly the entire JVM world.
