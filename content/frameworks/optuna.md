---
name: Optuna
slug: optuna
rank: 56
language: python
description: Hyperparameter optimization framework with an imperative define-by-run API, pruning of unpromising trials, and visualization tools.
logo: https://github.com/optuna.png?size=96
website: https://optuna.org
github: optuna/optuna
year: 2018
pricing: free
open_source: true
license: MIT
tool_type: data
tags: [hyperparameters, optimization, machine-learning, python, automl]
related_frameworks: [pytorch, scikit-learn, xgboost]
features:
  - "Search spaces defined with Python code"
  - "Pruning stops poor trials early"
  - "Parallel and distributed studies"
  - "Dashboard for results"
install:
  pip: "pip install optuna"
---

Optuna lets you write the search space inside the objective function, so branching and loops are natural. It tries many configurations, learns which look promising, and halts runs that are doing badly.

It works with any ML library, and the dashboard makes comparing trials easy. Hyperparameter search costs compute, so set budgets.
