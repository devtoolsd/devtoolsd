---
name: Erlang
slug: erlang
rank: 52
description: Concurrent, fault-tolerant language from Ericsson, the foundation of the BEAM VM that also powers Elixir.
logo: https://upload.wikimedia.org/wikipedia/commons/0/04/Erlang_logo.svg
website: https://erlang.org
github: erlang/otp
year: 1986
paradigm: [functional, concurrent, distributed]
typing: dynamic
compilation: compiled
tags: [distributed, fault-tolerant, telecom, real-time, backend]
---

Erlang was built by Ericsson to power telephone switches that could not go down. Its actor model, supervision trees, and hot code reloading enable systems with "nine nines" (99.9999999%) uptime. WhatsApp ran on Erlang and scaled to 2 million concurrent connections per server. Elixir inherits the BEAM VM and all its reliability guarantees.

Erlang's processes are lightweight and isolated, so a failure in one does not take down the rest, and OTP supplies patterns such as supervisors for building self-healing systems. WhatsApp, RabbitMQ, and many telecom systems rely on it. Its syntax feels unusual at first, and Elixir offers a more modern way to use the same runtime.
