---
name: SWR
slug: swr
rank: 62
language: typescript
description: React hooks library for data fetching that returns cached data first, then revalidates, from the team at Vercel.
logo: https://github.com/vercel.png?size=96
website: https://vercel.com/oss/swr
github: vercel/swr
year: 2019
pricing: free
open_source: true
license: MIT
library_type: http
tags: [data-fetching, react, cache, stale-while-revalidate, hooks]
frameworks: [react, nextjs]
related_libraries: [tanstack-query, axios]
---

SWR stands for stale-while-revalidate: show cached data immediately, then fetch fresh data in the background and update. A hook, `useSWR(key, fetcher)`, returns data, error, and loading state, and takes care of caching, deduplication, focus revalidation, and retries.

It is small and easy to learn, and fits naturally with Next.js.

TanStack Query offers a larger feature set, including mutations with optimistic updates, devtools, and more control over cache behavior, so it tends to win for complex apps. SWR is a good choice when you want a minimal solution for reads.
