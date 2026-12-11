---
name: fastlane
slug: fastlane
rank: 60
website: https://fastlane.tools
description: Automates building, signing, testing, and releasing iOS and Android apps with lanes defined in Ruby.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: fastlane/fastlane
logo: https://github.com/fastlane.png?size=96
docs_url: https://docs.fastlane.tools
categories: [mobile, ci-cd]

tags: [ios, android, release, automation, ruby]
platforms: [macos, linux]
languages: [ruby]
language: ruby
features:
  - Lanes that script builds, tests, and uploads
  - match for sharing code signing certificates
  - Uploads to App Store Connect and Google Play
  - Screenshot and metadata automation
install: |
  brew install fastlane
---

Releasing a mobile app by hand involves provisioning profiles, version bumps, screenshots, and uploads to the stores. fastlane scripts those steps as lanes in a `Fastfile` and runs them locally or in CI. Its `match` tool keeps iOS certificates in a shared encrypted repository so every machine can sign builds.

It has been the standard in mobile CI for years, and many teams use it with GitHub Actions or Bitrise.

It is written in Ruby, which adds a dependency to a Swift or Kotlin project, and it can break when Apple changes its tooling. Expo EAS offers an alternative for React Native teams. For native iOS and Android apps, it is still hard to avoid.
