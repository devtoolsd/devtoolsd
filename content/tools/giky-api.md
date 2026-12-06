---
name: Giky API
slug: giky-api
website: https://gikyapi.com/
description: REST API for asynchronous image and video generation with a public model, parameter, and price catalog.
tool_type: api
pricing: paid
open_source: false
docs_url: https://gikyapi.com/docs/
tags:
  - image-generation
  - video-generation
  - rest-api
platforms:
  - web
features:
  - Read-only JSON model catalog with USD rates, availability, and request parameters
  - Server-side bearer authentication for generation jobs
  - Asynchronous job submission and status polling
featured: false
---

Start with the model catalog from a terminal or a backend.

```sh
curl -fsS https://gikyapi.com/api/catalog
```

The catalog is free to read without an account or API key. It can supply model pickers and cost estimates. Sending a generation job requires a bearer API key and prepaid balance. Check the API reference for the input schema of each model and the status endpoint.
