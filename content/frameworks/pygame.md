---
name: Pygame
slug: pygame
rank: 54
language: python
description: Set of Python modules for writing 2D games, handling graphics, sound, and input on top of SDL.
logo: https://github.com/pygame.png?size=96
website: https://www.pygame.org
github: pygame/pygame
year: 2000
pricing: free
open_source: true
license: LGPL-2.1
tool_type: other
tags: [games, python, 2d, sdl, education]
related_frameworks: [phaser, godot]
features:
  - "Windows, drawing, and image handling"
  - "Sound and music playback"
  - "Keyboard, mouse, and gamepad input"
  - "Community edition pygame-ce with extra features"
install:
  pip: "pip install pygame"
---

Pygame wraps SDL so Python programmers can open a window, draw sprites, play sounds, and read input in a few lines. It has been a way to learn programming through games for over two decades, and the community has produced tutorials, game jams, and a fork called pygame-ce with newer features.

You write your own game loop, which teaches how games work instead of hiding it behind an engine.

It is not suited to 3D or very high performance games, and Python's speed limits what you can do. For serious 2D projects, Godot or a JavaScript framework may be better, but for learning and small games it remains delightful.
