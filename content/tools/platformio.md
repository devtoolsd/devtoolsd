---
name: PlatformIO
slug: platformio
rank: 50
website: https://platformio.org
description: Cross-platform ecosystem for embedded development with a unified build system, library manager, and VS Code integration for hundreds of boards.
tool_type: build
pricing: freemium
open_source: true
license: Apache-2.0
github: platformio/platformio-core
logo: https://github.com/platformio.png?size=96
docs_url: https://docs.platformio.org
categories: [dev-environments, build-tools]
tags: [embedded, microcontroller, arduino, esp32, vscode]
platforms: [windows, macos, linux]
languages: [python]
language: python
features:
  - One configuration file for many boards and frameworks
  - Dependency management for libraries
  - Unit testing and debugging
  - VS Code extension
install: |
  pip install platformio
---

PlatformIO fixes much of what is clumsy about Arduino's IDE. A `platformio.ini` file lists your board, framework, and libraries, and the same project builds for AVR, ESP32, STM32, and others.

It brings version-controlled configuration, CI-friendly builds, and a debugger to embedded projects. The learning curve is small if you have used a package manager before.
