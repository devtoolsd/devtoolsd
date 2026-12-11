---
name: KiCad
slug: kicad
rank: 48
website: https://www.kicad.org
description: Free, open-source electronics design suite for schematics and printed circuit boards, widely used by hobbyists and professionals.
tool_type: design
pricing: free
open_source: true
license: GPL-3.0-or-later
docs_url: https://docs.kicad.org
categories: [design]
tags: [electronics, pcb, schematic, hardware, open-hardware]
platforms: [windows, macos, linux]
languages: [cpp]
language: cpp
features:
  - Schematic capture and PCB layout
  - 3D viewer and design rule checks
  - Large libraries of symbols and footprints
  - Scripting through Python
install: |
  brew install --cask kicad
---

KiCad lets you design a circuit board without a license fee. Draw the schematic, lay out the board, run design rule checks, and export files in the format manufacturers expect.

It grew from a hobbyist tool to something real companies use, with support from CERN and sponsors. It is a natural companion to PlatformIO for firmware, giving software developers a path to build their own hardware.
