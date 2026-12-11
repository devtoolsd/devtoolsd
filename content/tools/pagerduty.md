---
name: PagerDuty
slug: pagerduty
rank: 52
website: https://www.pagerduty.com
description: Incident response platform that routes alerts to on-call engineers with schedules, escalations, and automation.
tool_type: monitoring
pricing: paid
open_source: false
docs_url: https://support.pagerduty.com/docs
categories: [monitoring]

tags: [on-call, incidents, alerting, sre, saas]
platforms: [web]
company: PagerDuty
features:
  - On-call schedules and escalation policies
  - Integrations with hundreds of monitoring tools
  - Mobile app with phone and push alerts
  - Incident workflows and postmortems
---

PagerDuty is the system that wakes you at three in the morning. Monitoring tools send alerts, and PagerDuty decides who is on call, calls their phone, and escalates if nobody answers. It also supports incident coordination with chat integrations, status updates, and postmortem templates.

It has integrations with essentially every monitoring product, which makes it the glue between them and your humans.

It costs money per user, and on-call tools tempt teams to alert on too much. Good practice is to page only on symptoms that need immediate action. Alternatives such as Opsgenie, Grafana OnCall, and incident.io overlap, and some of them have changed ownership or product direction recently.
