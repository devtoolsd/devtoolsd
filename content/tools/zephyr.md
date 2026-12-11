---
name: Zephyr
slug: zephyr
rank: 44
website: https://www.zephyrproject.org
description: Open-source real-time operating system from the Linux Foundation for resource-constrained devices, with broad hardware support and networking.
tool_type: runtime
pricing: free
open_source: true
license: Apache-2.0
github: zephyrproject-rtos/zephyr
logo: https://github.com/zephyrproject-rtos.png?size=96
docs_url: https://docs.zephyrproject.org
categories: [dev-environments]
tags: [rtos, embedded, iot, bluetooth, c]
platforms: [linux, macos, windows]
company: Linux Foundation
languages: [c]
language: c
features:
  - Scalable RTOS for small microcontrollers
  - Hundreds of supported boards
  - Bluetooth, Thread, and TCP/IP stacks
  - West tool and devicetree configuration
install: |
  pip install west
---

Zephyr is a modern RTOS with a Linux-like development style: Kconfig for options, devicetree for hardware, and a rich set of subsystems for networking and power management. Companies like Nordic and NXP ship it with their chips.

It has a steeper learning curve than Arduino and FreeRTOS, but the structure pays off in larger firmware. Safety certification efforts are underway for regulated products.
