---
name: Appium
slug: appium
rank: 58
website: https://appium.io
description: Open-source automation framework for mobile apps on iOS, Android, and other platforms, using the WebDriver protocol and many language clients.
tool_type: testing
pricing: free
open_source: true
license: Apache-2.0
github: appium/appium
logo: https://github.com/appium.png?size=96
docs_url: https://appium.io/docs/en/latest
categories: [testing]
tags: [mobile, ui-testing, webdriver, ios, android]
platforms: [macos, linux, windows]
languages: [javascript]
language: javascript
features:
  - Drives native, hybrid, and mobile web apps
  - Client libraries for Java, Python, JavaScript, and more
  - Pluggable drivers for iOS, Android, Windows, and Mac
  - Works with real devices and cloud device farms
install: |
  npm install -g appium
---

Appium lets you write UI tests for mobile apps in the same style as Selenium tests for browsers. A server receives WebDriver commands and translates them into the platform's native automation, using XCUITest on iOS and UiAutomator on Android.

It is flexible and language-neutral, which suits QA teams with mixed skills. Tests can be slower and flakier than platform-native ones, so keep the suite focused on important flows. Cloud providers like BrowserStack offer real devices to run it on.
