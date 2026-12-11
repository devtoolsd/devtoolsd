---
name: FastMCP
slug: fastmcp
rank: 62
language: python
description: The fast, Pythonic way to build MCP servers and clients, using decorators to turn functions into tools.
logo: https://github.com/PrefectHQ.png?size=96
website: https://gofastmcp.com
github: PrefectHQ/fastmcp
year: 2024
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, mcp, python, servers, tools]
related_frameworks: [fastapi, pydantic-ai, claude-agent-sdk]
features:
  - "Decorators turn functions into tools, resources, and prompts"
  - "Client library and proxy for composing servers"
  - "Auth, middleware, and OpenAPI or FastAPI conversion"
  - "stdio and HTTP transports"
install:
  pip: "pip install fastmcp"
---

FastMCP does for MCP servers what FastAPI did for web APIs. You write a regular Python function with type hints and a docstring, decorate it, and the library generates the schema the model needs and handles the protocol. A working server is about ten lines.

It grew from a personal project by Jeremiah Lowin into the standard way to build servers in Python, and a version of it was folded into the official SDK. The standalone package goes further with auth, middleware, server composition, and tools that turn an existing OpenAPI spec into an MCP server.

If you have an internal API or script you want an agent to use, FastMCP is the fastest path. Keep tool descriptions precise and limit what each tool can do, since the model decides when to call them.

## Quick start

```python
from fastmcp import FastMCP

mcp = FastMCP("Demo")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

if __name__ == "__main__":
    mcp.run()
```
