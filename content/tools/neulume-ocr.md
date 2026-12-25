---
name: NeuLume OCR
slug: neulume-ocr
rank: 20
website: https://ocr.neulume.ai/en/developers/
description: OCR API and web tool for extracting burned-in subtitles from video frames and batch-processing up to 1,000 images, with a local stdio MCP server.
tool_type: api
pricing: freemium
open_source: false
github: neulume/neulume-ocr-mcp
logo: https://ocr.neulume.ai/favicon.ico
docs_url: https://ocr.neulume.ai/en/docs/
categories: [api-tools, mcp]

tags: [ocr, subtitles, video, batch-ocr, mcp]
platforms: [web]
company: NeuLume
features:
  - Extracts burned-in subtitles and on-screen text from video frames to SRT or WebVTT
  - Batch OCR of up to 1,000 images or screenshots per batch, exported as XLSX or JSONL
  - REST API v1 at https://ocr.neulume.ai/api/v1 with API key authentication
  - Local stdio MCP server (public GitHub repo, no license declared)
---

NeuLume OCR is a hosted OCR service aimed at two jobs: pulling burned-in (hardcoded) subtitles and other on-screen text out of video frames, and running OCR over large sets of images or screenshots. Video results export as SRT or WebVTT, and image batches of up to 1,000 files export as XLSX or JSONL. Developers can call the REST API v1 or connect a local stdio MCP server from the public `neulume/neulume-ocr-mcp` repository.

Pricing is freemium and pay as you go. There is a free trial of 300 credits or 5 files without login, and usage beyond that comes from one-time credit packs starting at $4.99, with no subscription.

It fits teams that need subtitle extraction or bulk screenshot OCR without hosting their own OCR stack. The service itself is proprietary, so it is not a fit if you need a self-hosted or open-source engine; the MCP connector repo also has no declared open-source license.

























