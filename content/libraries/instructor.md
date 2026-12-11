---
name: Instructor
slug: instructor
rank: 58
language: python
description: Library for getting structured, validated outputs from LLMs by defining Pydantic models, with automatic retries on invalid responses.
logo: https://github.com/567-labs.png?size=96
website: https://python.useinstructor.com
github: 567-labs/instructor
year: 2023
pricing: free
open_source: true
license: MIT
library_type: validation
tags: [llm, structured-output, pydantic, extraction, function-calling]
frameworks: [fastapi, langchain]
related_libraries: [pydantic, zod]
---

Instructor patches an LLM client so that you pass a Pydantic model as the response type and get back a validated object. Under the hood it uses tool calling or JSON mode, checks the result against your schema, and asks the model to try again with the error message if validation fails.

That makes data extraction, classification, and parsing from free text far less fragile than regex on a chat response. It supports many providers and has versions for other languages.

Provider SDKs now offer built-in structured output, which covers simple cases. Instructor still helps with retries, multi-step validation, and consistency across vendors.
