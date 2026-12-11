---
name: Detox
slug: detox
rank: 40
language: javascript
description: Gray-box end-to-end testing framework for React Native apps from Wix, which synchronizes with the app to reduce flaky tests.
logo: https://github.com/wix.png?size=96
website: https://wix.github.io/Detox
github: wix/Detox
year: 2016
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [react-native, e2e, mobile, testing, jest]
related_frameworks: [react-native, jest, expo]
features:
  - "Runs tests against real simulators or devices"
  - "Waits automatically for animations and network"
  - "Jest integration"
  - "CI-friendly"
install:
  npm: "npm install detox --save-dev"
---

Detox watches the app's internal activity, such as network calls and animations, and proceeds only when it is idle. That reduces the arbitrary sleeps that make mobile tests flaky.

Setup involves native configuration, which can be fiddly. Maestro offers a simpler alternative for basic flows.
