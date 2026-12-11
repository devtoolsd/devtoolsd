---
name: Carbon
slug: carbon
rank: 52
language: php
description: Date and time library for PHP that extends DateTime with a fluent API, human-readable differences, and localization, bundled with Laravel.
logo: https://github.com/CarbonPHP.png?size=96
website: https://carbon.nesbot.com
github: CarbonPHP/carbon
year: 2012
pricing: free
open_source: true
license: MIT
library_type: utility
tags: [dates, time, php, laravel, localization]
frameworks: [laravel]
related_libraries: []
---

Carbon lets you write `now()->addDays(3)->diffForHumans()` and get "3 days from now." Laravel returns Carbon objects from date columns, so most Laravel developers use it daily.

It is immutable when you want it to be, and the `CarbonImmutable` class avoids accidental mutation bugs. Time zones need care, as in any date library.
