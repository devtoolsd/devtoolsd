---
name: AX Engine SGLang
slug: ax-engine-sglang
rank: 35
website: https://github.com/defai-digital/ax-engine-sglang
description: Open-source SGLang add-on for evaluating speculative-decode state replay on supported NVIDIA systems.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: defai-digital/ax-engine-sglang
docs_url: https://github.com/defai-digital/ax-engine-sglang#readme
categories: [llm-runtimes]
tags: [llm, inference, speculative-decoding, cuda, sglang]
platforms: [linux]
languages: [python]
language: python
features:
  - Replays Gated DeltaNet state for the accepted prefix after DFlash2 verification
  - Runs with SGLang's request scheduling and OpenAI-compatible serving
  - Publishes benchmark settings and output-agreement checks
---

AX Engine adds speculative-decode replay for supported hybrid language models on Linux and NVIDIA GPUs. It reconstructs accepted-prefix recurrent state while SGLang retains responsibility for request scheduling and serving.

On a 120 W Jetson Thor with Qwen3.8-27B NVFP4 and matched DFlash2 block 8, aggregate throughput at four concurrent clients was 81.24 output tokens/s for stock SGLang and 91.48 for AX replay. The runs returned 20/20 exact greedy outputs and counted 758 request verifications per route. At eight clients output throughput was 114.76 versus 139.96 tokens/s, with 18/20 exact outputs. Both differences were confined to the 2,266-token prompt.

![Jetson Thor output throughput for stock SGLang 1.0.0 and AX Engine by client count](https://raw.githubusercontent.com/defai-digital/ax-engine-sglang/v1.0.1/docs/figures/jetson-thor-sglang-v1-throughput.svg)

[Run configuration and results](https://github.com/defai-digital/ax-engine-sglang/blob/16bc3411c3932c6b273f9ec220913659056cd0cd/results/sglang_v1_stock_vs_ax_thor_2026-12-10/REPORT.md)
