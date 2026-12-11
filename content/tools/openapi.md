---
name: OpenAPI Specification
slug: openapi
rank: 86
website: https://www.openapis.org
description: Standard, language-agnostic format for describing HTTP APIs, used to generate documentation, clients, servers, and tests.
tool_type: api
pricing: free
open_source: true
license: Apache-2.0
github: OAI/OpenAPI-Specification
logo: https://github.com/OAI.png?size=96
docs_url: https://spec.openapis.org/oas/latest.html
categories: [api-tools]

tags: [openapi, swagger, rest, specification, documentation]
platforms: [web]
company: OpenAPI Initiative
features:
  - YAML or JSON description of paths, parameters, and schemas
  - Powers Swagger UI, Redoc, and code generators
  - Version 3.1 aligns with JSON Schema
  - Governed by the Linux Foundation
---

OpenAPI, formerly known as Swagger, is how most REST APIs describe themselves. A single YAML file lists the endpoints, parameters, request bodies, and response shapes, and tools turn that into interactive docs, client libraries, mock servers, and validation. Many API frameworks, including FastAPI, generate it automatically.

The same description serves people and machines. Documentation sites such as Swagger UI and Redoc render it, generators produce SDKs in many languages, and AI agents increasingly use it to understand how to call an API. MCP servers are sometimes generated from it.

Writing it by hand gets tedious on large APIs, so teams either generate it from code or design it first and generate the server stubs. Either way, keep the document in version control and lint it with a tool like Spectral.
