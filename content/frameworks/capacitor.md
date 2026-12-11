---
name: Capacitor
slug: capacitor
rank: 66
language: typescript
description: Cross-platform runtime from the Ionic team that wraps a web app in a native iOS and Android shell with access to device APIs.
logo: https://github.com/ionic-team.png?size=96
website: https://capacitorjs.com
github: ionic-team/capacitor
year: 2019
pricing: free
open_source: true
license: MIT
tool_type: mobile
tags: [mobile, hybrid, webview, ios, android, ionic]
related_frameworks: [ionic, react-native, expo]
features:
  - "Runs any web app as a native app"
  - "Plugins for camera, filesystem, push notifications, and more"
  - "Native projects you can open in Xcode and Android Studio"
  - "Works with React, Vue, Angular, or plain JavaScript"
install:
  npm: "npm install @capacitor/core @capacitor/cli && npx cap init"
---

Capacitor takes the web app you already have and packages it as an iOS and Android app. A native shell hosts your site in a web view, and plugins expose camera, files, notifications, and other device features to JavaScript. Native projects live in your repo, so you can open them in Xcode or Android Studio and add custom code.

It grew out of Ionic's earlier Cordova-based tooling and is simpler to work with. You can use it with any front-end framework, not only Ionic.

Because the UI is web content, it will not feel as native as React Native or Flutter for very demanding interfaces. For content apps, internal tools, and teams with strong web skills, it is a quick route to the app stores.
