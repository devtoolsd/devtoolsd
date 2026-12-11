---
name: OpenAI Python SDK
slug: openai-python
rank: 74
language: python
description: Official Python client for the OpenAI API, with typed responses, streaming, async support, and helpers for the Responses API and structured outputs.
logo: https://github.com/openai.png?size=96
website: https://platform.openai.com/docs/libraries
github: openai/openai-python
year: 2020
pricing: free
open_source: true
license: Apache-2.0
library_type: http
tags: [openai, llm, sdk, api, async]
frameworks: [fastapi]
related_libraries: [httpx, pydantic, instructor]
---

The SDK wraps OpenAI's endpoints and uses httpx and Pydantic internally. Many other providers and gateways offer OpenAI-compatible APIs, so the same client works with local servers and alternatives by changing a base URL.

Pin the version in production, since the API surface evolves. It also works with Azure OpenAI through a dedicated class.
