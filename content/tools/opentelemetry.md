---
name: OpenTelemetry
slug: opentelemetry
rank: 86
website: https://opentelemetry.io
description: Vendor-neutral standard and set of SDKs for generating traces, metrics, and logs, with a collector to route them anywhere.
tool_type: monitoring
pricing: free
open_source: true
license: Apache-2.0
github: open-telemetry/opentelemetry-specification
logo: https://github.com/open-telemetry.png?size=96
docs_url: https://opentelemetry.io/docs
categories: [monitoring]

tags: [tracing, metrics, logs, cncf, instrumentation]
platforms: [linux, macos, windows]
company: CNCF
features:
  - APIs and SDKs for most languages
  - Auto-instrumentation for common frameworks
  - Collector that receives, processes, and exports telemetry
  - Semantic conventions, including for generative AI
  - Supported by nearly every observability vendor
---

OpenTelemetry, usually shortened to OTel, merged the OpenTracing and OpenCensus projects into one standard. You instrument your application once with its SDK, send data in the OTLP format, and choose any backend, such as Jaeger, Prometheus, Grafana, Datadog, or Honeycomb. That avoids locking your code to a vendor's agent.

Auto-instrumentation can add tracing to many frameworks with no code changes, and the Collector acts as a pipeline that batches, filters, and redirects telemetry. It is among the most active CNCF projects after Kubernetes.

The learning curve is real, with many packages and configuration choices, and signals like logs matured more slowly than traces and metrics. LLM tools such as Langfuse and Phoenix build on its conventions, so telemetry for AI applications can use the same pipeline.
