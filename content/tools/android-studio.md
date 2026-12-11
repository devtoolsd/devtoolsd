---
name: Android Studio
slug: android-studio
rank: 76
website: https://developer.android.com/studio
description: Google's official IDE for Android development, built on IntelliJ with an emulator, layout tools, and Gemini assistance.
tool_type: editor
pricing: free
open_source: false
docs_url: https://developer.android.com/studio/intro
categories: [editors-ides, mobile]

tags: [ide, android, kotlin, gradle, google]
platforms: [macos, linux, windows]
company: Google
languages: [kotlin, java]
language: kotlin
features:
  - Android Emulator and device manager
  - Layout editor and Jetpack Compose previews
  - Profilers for CPU, memory, and network
  - Gradle-based build and Play Console integration
  - Gemini coding assistance
install: |
  brew install --cask android-studio
---

Android Studio is the supported way to build Android apps. It combines an IntelliJ-based editor with an emulator, layout and Compose preview tools, profilers, and the Gradle build system tuned for Android. New SDK versions and platform tools appear there first.

Developers working with Kotlin, Jetpack Compose, or the older XML views will spend most of their day inside it. Gemini features add chat and agent help in the editor.

It is a resource hog, with an emulator that wants plenty of RAM and a Gradle build that can take a while. Flutter and React Native developers still use it for the SDK and emulators. If you target Android, learn its shortcuts and profilers early.
