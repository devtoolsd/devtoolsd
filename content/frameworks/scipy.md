---
name: SciPy
slug: scipy
rank: 88
language: python
description: Fundamental library for scientific computing in Python, covering optimization, linear algebra, statistics, signal processing, and more.
logo: https://github.com/scipy.png?size=96
website: https://scipy.org
github: scipy/scipy
year: 2001
pricing: free
open_source: true
license: BSD-3-Clause
tool_type: data
tags: [science, numerical, statistics, optimization, python]
related_frameworks: [numpy, pandas, scikit-learn, jax]
features:
  - "Optimization, root finding, and curve fitting"
  - "Sparse matrices and linear algebra routines"
  - "Statistical distributions and tests"
  - "Signal processing, interpolation, and integration"
install:
  pip: "pip install scipy"
---

SciPy builds on NumPy to supply the numerical routines scientists and engineers reach for daily. Need to minimize a function, fit a curve, solve a differential equation, or run a hypothesis test? There is a module for it, and the algorithms often wrap decades-old Fortran and C code that is both fast and trustworthy.

Many other libraries depend on it quietly. Scikit-learn uses SciPy for sparse matrices and optimization, and countless analysis scripts call `scipy.stats` without much fanfare.

It is not built for deep learning or dataframes, which belong to PyTorch and pandas or Polars. For classical numerical work in Python, it is the quiet workhorse that has been around since 2001 and keeps getting better.
