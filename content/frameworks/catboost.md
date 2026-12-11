---
name: CatBoost
slug: catboost
rank: 52
language: python
description: Gradient boosting library from Yandex that handles categorical features natively and produces strong results with little tuning.
logo: https://github.com/catboost.png?size=96
website: https://catboost.ai
github: catboost/catboost
year: 2017
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [machine-learning, gradient-boosting, categorical, python, r]
related_frameworks: [xgboost, lightgbm, scikit-learn]
features:
  - "Built-in categorical encoding"
  - "Strong defaults that reduce tuning"
  - "GPU training and model analysis tools"
  - "Python, R, and C++ APIs"
install:
  pip: "pip install catboost"
---

CatBoost shines on tables with many categorical columns, like user attributes and product types, where other libraries need manual encoding. Its ordered boosting approach helps reduce a type of target leakage.

Training can be slower than LightGBM on CPU, but results are often excellent out of the box. It is a good first baseline for business data.
