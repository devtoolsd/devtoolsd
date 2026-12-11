---
name: Swagger UI
slug: swagger-ui
rank: 70
website: https://swagger.io/tools/swagger-ui
description: Renders OpenAPI documents as interactive documentation where you can read about and try API endpoints in the browser.
tool_type: api
pricing: free
open_source: true
license: Apache-2.0
github: swagger-api/swagger-ui
logo: https://github.com/swagger-api.png?size=96
docs_url: https://github.com/swagger-api/swagger-ui#readme
categories: [api-tools, documentation]

tags: [openapi, swagger, docs, rest, interactive]
platforms: [web]
company: SmartBear
languages: [javascript]
language: javascript
features:
  - Interactive documentation generated from an OpenAPI file
  - Try it out buttons that send real requests
  - Embeds in any web page
  - Bundled by many frameworks including FastAPI and Spring
install: |
  docker run -p 8080:8080 -e SWAGGER_JSON=/spec/openapi.yaml -v $(pwd):/spec swaggerapi/swagger-ui
---

Swagger UI takes an OpenAPI file and shows it as a web page where every endpoint can be expanded, described, and executed. The "Try it out" button sends a real request and displays the response, which lets frontend developers and testers explore an API without writing code.

Frameworks such as FastAPI and Spring bundle it, so your API gets a `/docs` page for free. SmartBear maintains it.

It looks dated next to newer documentation tools such as Redoc, Scalar, and Stoplight Elements, which offer nicer layouts. It still gets the job done and is the interface many developers recognize first.
