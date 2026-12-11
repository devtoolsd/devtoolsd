---
name: SDL
slug: sdl
rank: 56
language: c
description: Simple DirectMedia Layer, a cross-platform library giving low-level access to windows, graphics, audio, and input, used by games and emulators.
logo: https://github.com/libsdl-org.png?size=96
website: https://www.libsdl.org
github: libsdl-org/SDL
year: 1998
pricing: free
open_source: true
license: Zlib
tool_type: game
tags: [c, games, graphics, audio, input]
related_frameworks: [raylib, love2d]
features:
  - "Window, event, and input handling"
  - "GPU API and 2D renderer"
  - "Audio and gamepad support"
  - "Runs on Windows, macOS, Linux, mobile, and consoles"
install:
  brew: "brew install sdl3"
---

SDL sits beneath countless games, engines, and emulators, abstracting away platform differences. Valve has long supported it, and it provides the foundation of many ports to Linux.

SDL 3 modernized the API with a GPU abstraction. You will write more code than with higher-level frameworks, but you gain control and portability.
