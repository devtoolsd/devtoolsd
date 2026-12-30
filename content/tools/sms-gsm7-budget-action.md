---
name: SMS GSM-7 budget
slug: sms-gsm7-budget-action
rank: 20
website: https://github.com/blureshot/sms-gsm7-budget-action
description: Check CSV message templates for unexpected Unicode and SMS segment overruns in CI.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: blureshot/sms-gsm7-budget-action
docs_url: https://blureshot.github.io/sms-gsm7-budget-action/
categories: [ci-cd]
tags: [sms, gsm, github-actions]
platforms: [linux, macos]
languages: [python]
---

A single curly apostrophe can push a reminder into Unicode encoding and split it into multiple SMS segments. This Python CLI and composite GitHub Action check a CSV of messages before deployment. Each row can set its own segment limit and allow Unicode when a translation needs it.

The report shows the encoding, unit count and segment count for each row without printing the message. Render placeholders with representative values first. The estimate uses standard multipart headers, so compare it with your provider's rules for the destination.
