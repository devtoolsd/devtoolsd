---
name: python-dotenv
slug: python-dotenv
rank: 56
language: python
description: Reads key-value pairs from a .env file and sets them as environment variables for local development.
website: https://saurabh-kumar.com/python-dotenv
github: theskumar/python-dotenv
year: 2014
pricing: free
open_source: true
license: BSD-3-Clause
library_type: utility
tags: [env, configuration, twelve-factor, python, secrets]
frameworks: [django, flask, fastapi]
related_libraries: [pydantic]
---

The Twelve-Factor App says configuration belongs in the environment. python-dotenv loads a `.env` file into `os.environ` so you can follow that rule locally without exporting variables by hand. Call `load_dotenv()` at startup and your settings are available.

It supports variable expansion, multiline values, and a command-line interface.

Never commit `.env` files with real secrets, and list them in `.gitignore`. In production, set variables in your platform instead. Pydantic Settings can read `.env` too, and adds validation, which many projects prefer.
