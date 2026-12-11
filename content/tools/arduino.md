---
name: Arduino
slug: arduino
rank: 62
website: https://www.arduino.cc
description: Open-source electronics platform with beginner-friendly boards, an IDE, and a huge library ecosystem for hardware prototyping.
tool_type: editor
pricing: free
open_source: true
license: GPL-3.0
github: arduino/Arduino
logo: https://github.com/arduino.png?size=96
docs_url: https://docs.arduino.cc
categories: [dev-environments]
tags: [embedded, microcontroller, hardware, c-plus-plus, education]
platforms: [windows, macos, linux]
company: Arduino
languages: [cpp]
language: cpp
features:
  - Simple C++ sketches with setup and loop
  - Library manager with thousands of libraries
  - Supports many boards, including ESP32 through cores
  - Arduino CLI and cloud editor
install: |
  brew install --cask arduino-ide
---

Arduino made microcontrollers approachable. You plug in a board, write a short sketch that reads a sensor or blinks an LED, and upload it, with an enormous number of tutorials and libraries available.

For serious projects, many developers move to PlatformIO or ESP-IDF for better tooling, but the Arduino core still runs on countless boards. It is the usual first step into embedded programming.
