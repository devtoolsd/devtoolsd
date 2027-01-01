---
name: aikstockdata
slug: aikstockdata
rank: 40
website: https://aikstockdata.com
description: Free Korean stock data API and remote MCP server covering KOSPI, KOSDAQ and KONEX prior-day settled closes plus DART disclosures with filing timestamps, with no API key or signup.
tool_type: api
pricing: free
open_source: false
license: aiksd-public-1.2
github: na77tech-creator/aikstockdata
docs_url: https://aikstockdata.com/en/api
categories: [api-tools, mcp]
tags: [finance, stocks, korea, dart, mcp, api]
platforms: [web]
company: SB Co., Ltd.
features:
  - Prior-day settled closing prices for 2,780 Korean listed stocks
  - DART public disclosures with exact filing times
  - Quarterly earnings, PER and PBR figures
  - JSON and CSV responses, OpenAPI document, and a 12-tool remote MCP server
---

aikstockdata is a free data API and remote MCP server for Korean equities. It covers KOSPI, KOSDAQ and KONEX stocks (2,780 listed, 2,774 active) with prior-day settled closing prices, DART public disclosures with exact filing timestamps, quarterly earnings, and PER/PBR figures. Data is served as JSON or CSV over plain HTTP, with an OpenAPI document and a 12-tool remote MCP server over Streamable HTTP at https://mcp.aikstockdata.com/mcp. No API key, secret or account is required.

Use it when an agent or script needs Korean market data and filings without a signup flow or a vendor contract. Market data comes from FSC public data under KOGL Type 1 (attribution required), and the dataset is published under aiksd-public-1.2, which permits non-commercial use with attribution but not commercial redistribution. Pick a commercial vendor if you need redistribution rights or intraday quotes; prior-day settled closes are published around 18:30 KST on trading days.
