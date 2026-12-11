---
name: FactoryBot
slug: factory-bot
rank: 50
language: ruby
description: Library for setting up Ruby objects as test data with named factories, traits, and associations, popular with RSpec and Rails.
logo: https://github.com/thoughtbot.png?size=96
website: https://github.com/thoughtbot/factory_bot
github: thoughtbot/factory_bot
year: 2008
pricing: free
open_source: true
license: MIT
library_type: testing
tags: [fixtures, testing, rails, rspec, test-data]
frameworks: [rails, rspec]
related_libraries: []
---

FactoryBot builds objects like `create(:user, :admin)` with sensible defaults, so each test states only what matters. It is an alternative to Rails fixtures.

Factories that create deep object graphs can slow suites, so favor `build` and `build_stubbed` where possible.
