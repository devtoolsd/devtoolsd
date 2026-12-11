---
name: .NET MAUI
slug: dotnet-maui
rank: 54
language: csharp
description: Microsoft's cross-platform framework for building native mobile and desktop apps from a single C# and XAML codebase.
logo: https://github.com/dotnet.png?size=96
website: https://dotnet.microsoft.com/apps/maui
github: dotnet/maui
year: 2022
pricing: free
open_source: true
license: MIT
tool_type: mobile
tags: [dotnet, csharp, xaml, mobile, desktop, cross-platform]
related_frameworks: [flutter, react-native, blazor]
features:
  - "One project targets Android, iOS, macOS, and Windows"
  - "XAML or C# for UI, with Hot Reload"
  - "Blazor Hybrid for web UI inside native apps"
  - "Full access to .NET libraries"
install:
  dotnet: "dotnet new maui -n MyApp"
---

.NET MAUI is the successor to Xamarin.Forms. You write a single C# project with XAML or code-based UI, and it renders native controls on Android, iOS, macOS, and Windows. Full access to the .NET ecosystem makes it attractive to existing .NET teams.

Blazor Hybrid lets you embed web UI inside the native shell, so teams can reuse Blazor components.

Its early releases were bumpy, with reports of bugs and tooling issues, and community sentiment is mixed compared with Flutter and React Native. Microsoft keeps improving it, and it makes sense for .NET shops that want to share code with their backend. There is no official Linux target.
