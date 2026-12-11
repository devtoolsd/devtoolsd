---
name: Capybara
slug: capybara
rank: 50
language: ruby
description: Acceptance testing library for web applications that simulates how a user interacts with your pages, used with RSpec and Minitest.
logo: https://github.com/teamcapybara.png?size=96
website: https://teamcapybara.github.io/capybara
github: teamcapybara/capybara
year: 2009
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [ruby, rails, acceptance-testing, browser, selenium]
related_frameworks: [rspec, minitest, selenium]
features:
  - "DSL such as visit, click_on, and fill_in"
  - "Drivers for rack_test and Selenium"
  - "Automatic waiting for asynchronous content"
  - "Rails system tests build on it"
install:
  gem: "gem install capybara"
---

Capybara lets you write tests that read like a user story: visit a page, fill in a form, click a button, and expect to see text. Waiting for JavaScript is handled for you, which reduces flakiness.

Rails system tests use it by default, and drivers connect it to real browsers. Playwright and Cypress offer modern alternatives outside the Ruby world.
