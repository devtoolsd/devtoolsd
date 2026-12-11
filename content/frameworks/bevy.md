---
name: Bevy
slug: bevy
rank: 62
language: rust
description: Data-driven game engine in Rust built around an entity component system, with a focus on modularity and fast compile times.
logo: https://github.com/bevyengine.png?size=96
website: https://bevy.org
github: bevyengine/bevy
year: 2020
pricing: free
open_source: true
license: MIT OR Apache-2.0
tool_type: game
tags: [game-engine, rust, ecs, 2d, 3d]
related_frameworks: [godot, leptos, dioxus]
features:
  - "Entity component system as the core design"
  - "2D and 3D rendering with wgpu"
  - "Plugins for every engine feature"
  - "Runs on desktop, mobile, and the web through WebAssembly"
install:
  cargo: "cargo add bevy"
---

Bevy organizes games around an ECS, where entities are IDs, components are plain data, and systems are functions that process them. That model fits Rust's ownership rules and makes parallelism almost automatic. Everything in the engine, from rendering to audio, is a plugin you can swap.

It has an enthusiastic community, many third-party crates, and a fast release cadence.

It does not have an official visual editor yet, and each release can bring breaking changes, so it suits programmers who enjoy building their own tooling. For learning ECS and making experimental or code-heavy games, it is a joy. Teams who need an editor and stability usually pick Godot or Unity.
