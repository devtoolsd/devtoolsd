---
name: Home Assistant
slug: home-assistant
rank: 66
website: https://www.home-assistant.io
description: Open-source home automation platform that runs locally and integrates thousands of devices and services, with a large community and add-ons.
tool_type: platform
pricing: free
open_source: true
license: Apache-2.0
github: home-assistant/core
logo: https://github.com/home-assistant.png?size=96
docs_url: https://www.home-assistant.io/docs
categories: [workflow-automation]
tags: [home-automation, iot, python, local-first, self-hosted]
platforms: [linux, web]
company: Open Home Foundation
languages: [python]
language: python
features:
  - Integrations for thousands of devices and services
  - Automations in a visual editor or YAML
  - Runs on a Raspberry Pi or a mini PC
  - Voice assistants and dashboards
install: |
  docker run -d --name homeassistant --network host -v ha-config:/config ghcr.io/home-assistant/home-assistant:stable
---

Home Assistant keeps your lights, sensors, and appliances under your own control instead of dependence on vendor clouds. It is one of the most active open-source projects on GitHub and a favorite playground for developers who like building automations.

It is written in Python, with custom integrations that anyone can add. Running it makes you a small-scale sysadmin, so plan backups and updates. The Open Home Foundation, a nonprofit, now stewards it.
