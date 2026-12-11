---
name: Open Interpreter
slug: open-interpreter
rank: 50
website: https://www.openinterpreter.com
description: Natural-language interface that lets a language model run code on your computer, from Python and shell to browser control.
tool_type: ai
pricing: free
open_source: true
license: AGPL-3.0
github: openinterpreter/openinterpreter
logo: https://github.com/openinterpreter.png?size=96
docs_url: https://docs.openinterpreter.com
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, code-execution, python]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Chat in the terminal while the model runs Python, JavaScript, and shell code
  - Approval prompts before code executes
  - Works with hosted or local models
  - Can be imported as a Python library
install: |
  pip install open-interpreter
---

Open Interpreter was an early demonstration of a simple idea: let the model write code, run it on your own machine, and look at the output. It handles data analysis, file wrangling, plotting, and system chores, all from a chat prompt in your terminal.

It asks for confirmation before running code by default. That matters, because the tool executes real commands with your permissions. Turning off the prompts is convenient and also how people delete things by accident.

The AGPL license is stricter than most in this category, so check it before embedding the project in a product. Newer agents have taken over most of its everyday uses, but it remains a clear, readable example of the code-execution pattern.
