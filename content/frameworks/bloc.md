---
name: Bloc
slug: bloc
rank: 46
language: dart
description: Predictable state management library for Dart and Flutter that uses events and states in a clear, testable pattern.
website: https://bloclibrary.dev
github: felangel/bloc
year: 2018
pricing: free
open_source: true
license: MIT
tool_type: mobile
tags: [flutter, dart, state-management, streams, architecture]
related_frameworks: [flutter, riverpod]
features:
  - "Events in, states out"
  - "Cubit for simpler cases"
  - "Widgets for building from state"
  - "Test utilities"
install:
  pub: "flutter pub add flutter_bloc"
---

Bloc enforces a clear flow: widgets send events, a bloc transforms them into states, and the UI listens. That discipline helps large teams keep apps predictable.

It involves more boilerplate than lighter options, and Cubit reduces it. Pick it when consistency and testability matter more than brevity.
