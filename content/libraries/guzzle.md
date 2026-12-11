---
name: Guzzle
slug: guzzle
rank: 70
language: php
description: Extensible PHP HTTP client with a simple interface for sending requests, async support, and PSR-7 compliance.
logo: https://github.com/guzzle.png?size=96
website: https://docs.guzzlephp.org
github: guzzle/guzzle
year: 2011
pricing: free
open_source: true
license: MIT
library_type: http
tags: [http, php, client, psr-7, async]
frameworks: [laravel, symfony]
related_libraries: [requests, axios]
---

Guzzle is the standard way to call external APIs from PHP. It supports synchronous and asynchronous requests, middleware, cookies, streaming, and retries, with objects that follow the PSR-7 standard so they interoperate with other libraries.

Laravel's HTTP client is a thin, friendly wrapper around it, and countless SDKs rely on it underneath.

Symfony's HttpClient is a capable alternative, and PSR-18 interfaces let you swap clients. For typical API calls in a Laravel app, you will use the wrapper rather than Guzzle directly.
