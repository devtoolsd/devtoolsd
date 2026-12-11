---
name: go-cmp
slug: go-cmp
rank: 44
language: go
description: Google's package for comparing Go values in tests, producing clear diffs and offering options for custom equality.
logo: https://github.com/google.png?size=96
website: https://pkg.go.dev/github.com/google/go-cmp/cmp
github: google/go-cmp
year: 2017
pricing: free
open_source: true
license: BSD-3-Clause
library_type: testing
tags: [testing, comparison, diff, go, assertions]
frameworks: []
related_libraries: [testify]
---

`cmp.Diff(want, got)` returns a readable description of differences between two values, and options such as ignoring fields or sorting slices cover real test needs. It is more precise than `reflect.DeepEqual`.

Many Go teams combine it with the standard testing package instead of an assertion library.
