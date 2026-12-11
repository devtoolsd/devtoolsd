---
name: Hypothesis
slug: hypothesis
rank: 56
language: python
description: Property-based testing library for Python that generates many inputs, finds failing cases, and shrinks them to minimal examples.
logo: https://github.com/HypothesisWorks.png?size=96
website: https://hypothesis.readthedocs.io
github: HypothesisWorks/hypothesis
year: 2013
pricing: free
open_source: true
license: MPL-2.0
library_type: testing
tags: [property-based-testing, fuzzing, pytest, python, strategies]
frameworks: [pytest, django]
related_libraries: []
---

Instead of writing a handful of examples, you describe the kind of input a function should accept, such as lists of integers, and Hypothesis tries hundreds of variations. When it finds a failure, it shrinks the input to the smallest one that still breaks.

It finds edge cases you would not think to test, like empty strings and huge numbers. Writing good properties takes practice, but the payoff in parsers, serializers, and algorithms is large.
