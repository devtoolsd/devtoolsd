---
name: The Composable Architecture
slug: swift-composable-architecture
rank: 40
language: swift
description: Library from Point-Free for building Swift apps with consistent, testable state management, composition, and side effects.
logo: https://github.com/pointfreeco.png?size=96
website: https://github.com/pointfreeco/swift-composable-architecture
github: pointfreeco/swift-composable-architecture
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: mobile
tags: [swift, swiftui, architecture, state-management, testing]
related_frameworks: [swiftui, uikit]
features:
  - "State, actions, reducers, and effects"
  - "Composition of features"
  - "Exhaustive testing tools"
  - "Works with SwiftUI and UIKit"
install:
  swift: ".package(url: \"https://github.com/pointfreeco/swift-composable-architecture\", from: \"1.0.0\")"
---

TCA provides a Redux-like architecture for Swift, designed alongside video lessons by Brandon Williams and Stephen Celis. Features are small reducers that compose, and a test store lets you assert each state change.

It is opinionated and has a learning curve, and it adds a dependency to the heart of your app. Teams that adopt it appreciate the consistency.
