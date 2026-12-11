---
name: Bubble Tea
slug: bubble-tea
rank: 56
language: go
description: Go framework for terminal apps based on the Elm architecture, with companion libraries Bubbles and Lip Gloss from Charm.
logo: https://github.com/charmbracelet.png?size=96
website: https://github.com/charmbracelet/bubbletea
github: charmbracelet/bubbletea
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: other
tags: [go, tui, terminal, elm-architecture, charm]
related_frameworks: [ratatui, textual]
features:
  - "Model, update, and view functions"
  - "Bubbles components such as text inputs and spinners"
  - "Lip Gloss for styling"
  - "Used by Crush, Glow, and Gum"
install:
  go: "go get github.com/charmbracelet/bubbletea"
---

Bubble Tea organizes a terminal app as a model, an update function that reacts to messages, and a view that renders the model to a string. That structure keeps complex interfaces predictable.

Charm's other libraries add widgets and styling, and tools like Crush, Glow, and Gum are built with it. If you like Go and want a polished terminal interface, it is the usual choice.
