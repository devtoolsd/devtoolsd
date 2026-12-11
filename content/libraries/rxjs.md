---
name: RxJS
slug: rxjs
rank: 70
language: typescript
description: Reactive programming library using observables to compose asynchronous and event-based code, central to Angular.
logo: https://github.com/ReactiveX.png?size=96
website: https://rxjs.dev
github: ReactiveX/rxjs
year: 2011
pricing: free
open_source: true
license: Apache-2.0
library_type: async
tags: [reactive, observables, streams, angular, async]
frameworks: [angular, nestjs]
related_libraries: [lodash]
---

RxJS models streams of events, such as clicks, WebSocket messages, and HTTP responses, as observables you can transform with operators like `map`, `debounceTime`, and `switchMap`. Complex asynchronous flows, such as type-ahead search with cancellation, become short pipelines.

Angular uses it throughout its HTTP client and router, which makes it a must-learn there, and NestJS exposes it for microservices.

The concept takes time to absorb, and overly clever operator chains are hard to debug. Promises and `async/await` cover most everyday needs, so many developers outside Angular use it sparingly. Angular's newer signals reduce, but do not remove, its role.
