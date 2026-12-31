---
name: The Jobs API
slug: the-jobs-api
rank: 32
website: https://thejobsapi.com
description: REST API for searching employer job postings and tracking openings, edits and closures by country.
tool_type: api
pricing: paid
open_source: false
logo: https://thejobsapi.com/logo.png
docs_url: https://thejobsapi.com/docs/changes
categories: [api-tools, data-engineering]
tags: [jobs, hiring, rest, change-data-capture]
platforms: [web]
company: Bookify Software Inc.
features:
  - Search postings by title, employer and location
  - Look up a posting by ID
  - Read ordered changes for one country at a time
  - Try a US sample without an API key
---

The Jobs API reads job postings from employer career sites and applicant tracking systems. A job board can use the search endpoint to fill its initial list, then use the changes feed to pick up edits and take down expired jobs. That last step matters when a posting disappears between two searches.

For a board covering several countries, keep a separate cursor for each one. Apply a page of events before saving its `next_since` value. If the import stops halfway through one country, the others can carry on from their own checkpoints.

The feed is useful when you need a local copy of postings that stays current. For a one-off search, the regular jobs endpoint is simpler. The free US sample is handy for testing a layout, but live data requires an account and an API key.
