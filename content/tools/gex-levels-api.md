---
name: GEX Levels API
slug: gex-levels-api
rank: 15
website: https://gex-levels.com/api
description: REST API for options exposure, projected NQ and ES levels and historical coverage checks in private research tools.
tool_type: api
pricing: paid
open_source: false
logo: https://gex-levels.com/assets/favicon.svg
docs_url: https://gex-levels.com/api/docs
categories: [api-tools, data-science]
tags: [options, market-data, rest, json]
company: GEX Levels
featured: false
---

A client can request NQ and ES together and read the source symbol and observation time for each market. The returned levels are projections derived from options. A missing gamma flip can arrive as a null value, so a chart should check availability before drawing a point.

The public sandbox returns synthetic JSON without a key and can simulate a rate limit. It is useful for testing a parser or retry policy. Production data requires a paid personal subscription. The service is a poor fit for order execution, a shared market feed or applications that need native futures quotes.
