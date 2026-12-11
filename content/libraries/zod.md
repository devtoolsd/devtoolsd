---
name: Zod
slug: zod
rank: 90
language: typescript
description: TypeScript-first schema declaration and validation, parse untrusted data and infer static types from schemas.
website: https://zod.dev
github: colinhacks/zod
year: 2020
pricing: free
open_source: true
license: MIT
library_type: validation
tags: [validation, schema, typescript, type-safe, parsing]
frameworks: [nextjs, react, remix, nestjs, astro]
related_libraries: [pydantic]
---

Zod schemas are runtime validators that also serve as TypeScript type sources, `z.infer<typeof schema>` extracts the static type automatically. It integrates with React Hook Form, tRPC, and Prisma. The API covers primitives, objects, arrays, unions, transforms, and refinements with a fluent chainable style.

Zod's `safeParse` returns a result object so you can handle bad input without exceptions, and schemas can be composed, extended, and transformed. It is widely used with tRPC, React Hook Form, and Next.js server actions to validate data at boundaries. Newer versions improved performance, and lighter alternatives like Valibot exist for bundle-sensitive code.
