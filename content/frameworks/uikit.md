---
name: UIKit
slug: uikit
rank: 70
language: swift
description: Apple's original framework for building iOS and iPadOS interfaces, still the foundation under SwiftUI and widely used in production apps.
website: https://developer.apple.com/documentation/uikit
year: 2008
pricing: free
open_source: false
license: Proprietary
tool_type: mobile
tags: [ios, apple, ui, swift, objective-c]
related_frameworks: [swiftui]
features:
  - "View controllers, views, and Auto Layout"
  - "Table and collection views for lists"
  - "Fine control over animation and gestures"
  - "Interoperates with SwiftUI through hosting controllers"
install:
  xcode: "Included with Xcode"
---

UIKit is the framework that iPhone apps were built with from the start, using view controllers, views, and Auto Layout to describe screens. Its table and collection views drive nearly every list you see in iOS apps, and its control over animation and gestures remains unmatched.

SwiftUI is Apple's newer declarative framework, but it is built on top of UIKit on iOS, and many production apps mix both through hosting controllers. Large existing codebases and tricky custom interfaces often still use UIKit directly.

Learning it helps you understand what SwiftUI is doing and fixes problems that SwiftUI cannot yet handle. For brand-new apps, starting with SwiftUI is the usual advice, with UIKit as the escape hatch.
