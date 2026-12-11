---
name: Compose Multiplatform
slug: compose-multiplatform
rank: 62
language: kotlin
description: JetBrains' declarative UI framework that shares Jetpack Compose code across Android, iOS, desktop, and web.
logo: https://github.com/JetBrains.png?size=96
website: https://kotlinlang.org/compose-multiplatform/
github: JetBrains/compose-multiplatform
year: 2021
pricing: free
open_source: true
license: Apache-2.0
tool_type: mobile
tags: [kotlin, multiplatform, ui, android, ios, desktop]
related_frameworks: [jetpack-compose, flutter, swiftui]
features:
  - "Shared Compose UI on Android, iOS, desktop, and web"
  - "Built on Kotlin Multiplatform"
  - "Same programming model as Jetpack Compose"
  - "iOS support stable since 2025"
install:
  gradle: "Create a project with the Kotlin Multiplatform wizard at kmp.jetbrains.com"
---

Compose Multiplatform extends Jetpack Compose beyond Android. You write composable functions once in Kotlin, and they render on iOS, desktop, and the web as well, using Skia for drawing. Business logic can be shared through Kotlin Multiplatform at the same time.

It gives Android teams a way to ship an iOS app without learning Swift UI code, and its iOS support reached stable status in 2025.

It competes with Flutter and React Native. Flutter has a larger ecosystem, while this option is attractive if your team already writes Kotlin. Platform-specific features still need native code, and the web target is the least mature of the four.
