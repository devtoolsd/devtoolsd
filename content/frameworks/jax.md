---
name: JAX
slug: jax
rank: 80
language: python
description: Google's library for high-performance numerical computing, combining NumPy-style code with automatic differentiation and XLA compilation.
logo: https://github.com/jax-ml.png?size=96
website: https://jax.dev
github: jax-ml/jax
year: 2018
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [ml, numerical-computing, autodiff, xla, tpu, python]
related_frameworks: [pytorch, tensorflow, numpy, keras]
features:
  - "NumPy-compatible API on CPU, GPU, and TPU"
  - "grad for automatic differentiation"
  - "jit for compiling functions with XLA"
  - "vmap and pmap for vectorization and parallelism"
install:
  pip: "pip install jax"
---

JAX takes the NumPy API you already know and adds composable function transformations. `grad` differentiates a function, `jit` compiles it with XLA, `vmap` vectorizes it across a batch, and you can nest them in any order. Because everything is functional, the transformations compose in ways that surprise people coming from PyTorch.

It is the foundation for a lot of research, especially at Google and on TPUs, and sits under libraries like Flax and Optax. Several large model training stacks were built on it.

The functional style has a learning curve, since mutating arrays in place is not allowed and randomness requires explicit keys. If you work mostly with off-the-shelf models, PyTorch is smoother. If you want fast numerical code and elegant transformations, JAX is a pleasure.

## Quick start

```python
import jax
import jax.numpy as jnp

def loss(w, x):
    return jnp.sum((w * x) ** 2)

grad_fn = jax.jit(jax.grad(loss))
print(grad_fn(jnp.array([1.0, 2.0]), jnp.array([3.0, 4.0])))
```
