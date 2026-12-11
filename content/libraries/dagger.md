---
name: Dagger
slug: dagger
rank: 58
language: java
description: Compile-time dependency injection framework for Java and Kotlin, with Hilt providing a simplified setup for Android apps.
logo: https://github.com/google.png?size=96
website: https://dagger.dev
github: google/dagger
year: 2012
pricing: free
open_source: true
license: Apache-2.0
library_type: utility
tags: [dependency-injection, android, hilt, java, kotlin]
frameworks: [jetpack-compose]
related_libraries: [kotlinx-coroutines]
---

Dagger generates the wiring code for your dependencies at build time, so errors appear during compilation and there is no reflection at runtime. That suits Android, where startup time matters.

Hilt standardizes the setup and is now recommended by Google. The error messages can be long, and Koin offers a lighter, runtime-based alternative.
