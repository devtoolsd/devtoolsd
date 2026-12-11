---
name: Microsoft Agent Framework
slug: microsoft-agent-framework
rank: 66
language: csharp
description: Microsoft's open-source SDK for building and orchestrating agents in .NET and Python, combining ideas from AutoGen and Semantic Kernel.
logo: https://github.com/microsoft.png?size=96
website: https://learn.microsoft.com/en-us/agent-framework
github: microsoft/agent-framework
year: 2025
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [ai, agents, microsoft, dotnet, python, workflows]
related_frameworks: [semantic-kernel, autogen, langgraph]
features:
  - "Agents with tools, memory, and middleware"
  - "Graph-based workflows for multi-agent orchestration"
  - "Python and .NET with the same concepts"
  - "MCP and Agent2Agent protocol support"
  - "OpenTelemetry observability"
install:
  dotnet: "dotnet add package Microsoft.Agents.AI"
  pip: "pip install agent-framework"
---

Microsoft Agent Framework is the company's attempt to unify its two agent efforts. From Semantic Kernel it takes enterprise-minded pieces like connectors, memory, and middleware, and from AutoGen it takes the multi-agent orchestration patterns. It targets both .NET and Python with parallel APIs.

It adds graph-based workflows with typed edges, checkpointing, and support for MCP and the Agent2Agent protocol, and it plugs into OpenTelemetry for tracing. Integration with Azure AI Foundry is a major reason to choose it.

It is newer than the projects it replaces, so expect API movement and fewer community examples. For teams already building on Azure and .NET, it is the path Microsoft is investing in.
