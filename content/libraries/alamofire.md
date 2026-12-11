---
name: Alamofire
slug: alamofire
rank: 62
language: swift
description: Elegant HTTP networking library for Swift on Apple platforms, wrapping URLSession with request chaining and validation.
logo: https://github.com/Alamofire.png?size=96
website: https://github.com/Alamofire/Alamofire
github: Alamofire/Alamofire
year: 2014
pricing: free
open_source: true
license: MIT
library_type: http
tags: [http, ios, swift, networking, urlsession]
frameworks: [swiftui, uikit]
related_libraries: [okhttp]
---

Alamofire builds on Apple's `URLSession` to make common networking tasks short: make a request, validate the status code, decode a `Codable` response, retry on failure. Interceptors handle authentication and retry logic, and upload and download progress are easy to track.

It has been a staple of iOS projects for a decade. Modern Swift concurrency and improvements in `URLSession` mean many apps now manage without it, especially for simple needs.

It remains useful for larger apps that value its request pipeline and conveniences. Evaluate whether the standard library is enough before adding a dependency to a new project.
