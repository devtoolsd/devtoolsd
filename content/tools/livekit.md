---
name: LiveKit
slug: livekit
rank: 50
website: https://livekit.io
description: Open-source WebRTC platform for real-time audio and video, widely used to build voice and video AI agents.
tool_type: platform
pricing: freemium
open_source: true
license: Apache-2.0
github: livekit/livekit
logo: https://github.com/livekit.png?size=96
docs_url: https://docs.livekit.io
categories: [api-tools, ai-app-builders]
tags: [webrtc, realtime, video, voice-agents, sfu]
platforms: [web, linux]
company: LiveKit
languages: [go]
language: go
features:
  - Selective forwarding unit for scalable calls
  - SDKs for web, mobile, and server
  - Agents framework that plugs models into live calls
  - Cloud or self-hosted
install: |
  brew install livekit
---

LiveKit provides the server and client libraries needed for real-time audio and video, handling the hard parts of WebRTC such as networking, scaling, and recording. You can use it to build meeting software, live streaming, or voice assistants.

Its Agents framework connects speech recognition, a language model, and speech synthesis to a call, which made it a popular base for voice AI applications. You can self-host the open-source server or use LiveKit Cloud.
