---
name: Maestro
slug: maestro
rank: 44
website: https://maestro.dev
description: Mobile and web UI testing framework where flows are written in simple YAML, with quick feedback and built-in tolerance for flakiness.
tool_type: testing
pricing: freemium
open_source: true
license: Apache-2.0
github: mobile-dev-inc/maestro
logo: https://github.com/mobile-dev-inc.png?size=96
docs_url: https://docs.maestro.dev
categories: [testing, mobile]
tags: [mobile, ui-testing, yaml, ios, android]
platforms: [macos, linux, windows]
languages: [kotlin]
language: kotlin
features:
  - Flows described in readable YAML files
  - Built-in waits and retries for unstable screens
  - Works for native, React Native, and Flutter apps
  - Studio app and cloud execution
install: |
  curl -fsSL "https://get.maestro.mobile.dev" | bash
---

Maestro aims to make mobile testing approachable. A test is a short YAML file listing steps such as launch the app, tap Login, and assert the home screen. It handles waiting for elements automatically, which removes a common source of flaky tests.

It is quick to learn and often replaces Appium for smaller teams. For deep device control or unusual platforms, Appium offers more power.
