---
name: Socket.IO
slug: socket-io
rank: 74
language: javascript
description: Real-time bidirectional event-based communication between browsers and servers, with reconnection and fallbacks built in.
logo: https://github.com/socketio.png?size=96
website: https://socket.io
github: socketio/socket.io
year: 2010
pricing: free
open_source: true
license: MIT
library_type: async
tags: [websocket, realtime, events, nodejs, chat]
frameworks: [express, nestjs, react]
related_libraries: [axios]
---

Socket.IO gives you named events that flow both ways: the server emits `message`, clients listen, and vice versa. It uses WebSocket when available and falls back to HTTP long polling, reconnects automatically, and supports rooms and namespaces for grouping connections.

It is the standard tool for chat, notifications, collaborative features, and live dashboards in the Node ecosystem, with clients for many languages.

It is not plain WebSocket, so a Socket.IO client cannot talk to a generic WebSocket server. Scaling across multiple servers needs an adapter such as Redis. If you only need server push, server-sent events are simpler. For rich bidirectional features, it is battle-tested.
