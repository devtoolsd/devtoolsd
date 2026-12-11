---
name: Django Ninja
slug: django-ninja
rank: 44
language: python
description: Fast, FastAPI-style framework for building APIs with Django, using Python type hints and Pydantic for validation and OpenAPI docs.
website: https://django-ninja.dev
github: vitalik/django-ninja
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [django, api, pydantic, openapi, python]
related_frameworks: [django, django-rest-framework, fastapi]
features:
  - "Type-hinted view functions"
  - "Automatic OpenAPI and Swagger UI"
  - "Works with Django ORM, auth, and admin"
  - "Async view support"
install:
  pip: "pip install django-ninja"
---

Django Ninja brings the FastAPI developer experience to Django projects. You declare a function with typed parameters, and the framework validates input, serializes output, and documents the endpoint.

It lets teams keep Django's ORM, admin, and ecosystem while avoiding the verbosity of DRF. DRF has more third-party packages, so check that the ones you need have equivalents.
