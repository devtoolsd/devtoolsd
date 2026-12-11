---
name: Semantic Kernel
slug: semantic-kernel
rank: 56
language: csharp
description: Microsoft's SDK for integrating LLMs into C#, Python, and Java applications with plugins, planners, and memory.
logo: https://github.com/microsoft.png?size=96
website: https://learn.microsoft.com/en-us/semantic-kernel
github: microsoft/semantic-kernel
year: 2023
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [ai, llm, microsoft, dotnet, plugins, agents]
related_frameworks: [microsoft-agent-framework, autogen, langchain]
features:
  - "Plugins that expose functions to the model"
  - "Connectors for Azure OpenAI, OpenAI, and other providers"
  - "Memory and vector store abstractions"
  - "Agent framework with multi-agent chat"
  - "C#, Python, and Java SDKs"
install:
  dotnet: "dotnet add package Microsoft.SemanticKernel"
  pip: "pip install semantic-kernel"
---

Semantic Kernel is the framework many .NET developers met first when they wanted to call an LLM from an enterprise application. It organizes capabilities as plugins, registers them with a kernel, and lets the model call them through function calling. The design leans toward dependency injection and the habits of C# shops.

Connectors cover Azure OpenAI, OpenAI, Hugging Face, and others, and there are abstractions for memory and vector stores. Agents and multi-agent chat were added later.

Microsoft has since announced the Agent Framework as a successor that blends it with AutoGen, so new projects should look there. Semantic Kernel remains supported and widely deployed, and moving between the two is expected to be manageable.
