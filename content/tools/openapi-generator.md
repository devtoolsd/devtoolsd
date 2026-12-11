---
name: OpenAPI Generator
slug: openapi-generator
rank: 52
website: https://openapi-generator.tech
description: Generates client SDKs, server stubs, and documentation in dozens of languages from an OpenAPI specification.
tool_type: api
pricing: free
open_source: true
license: Apache-2.0
github: OpenAPITools/openapi-generator
logo: https://github.com/OpenAPITools.png?size=96
docs_url: https://openapi-generator.tech/docs/installation
categories: [api-tools, build-tools]
tags: [openapi, codegen, sdk, client, server-stubs]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Over fifty client generators and many server frameworks
  - Customizable templates
  - CLI, Maven, Gradle, and Docker usage
  - Generates docs and mocks too
install: |
  npm install @openapitools/openapi-generator-cli -g
---

Hand-writing an API client for each language is tedious and error-prone. OpenAPI Generator reads your spec and produces SDKs for TypeScript, Python, Java, Go, and many more, as well as server skeletons.

Generated code quality varies by language and template, so evaluate the output before adopting it widely. Commercial SDK platforms like Speakeasy and Stainless offer more polished results for public APIs.
