---
name: Django REST Framework
slug: django-rest-framework
rank: 72
language: python
description: Toolkit for building web APIs on Django, with serializers, viewsets, authentication, and a browsable API.
logo: https://github.com/encode.png?size=96
website: https://www.django-rest-framework.org
github: encode/django-rest-framework
year: 2011
pricing: free
open_source: true
license: BSD-3-Clause
tool_type: web
tags: [api, rest, django, python, serializers]
related_frameworks: [django, fastapi, flask]
features:
  - "Serializers that validate and convert models to JSON"
  - "Viewsets and routers that generate CRUD endpoints"
  - "Authentication and permission classes"
  - "Browsable API for exploration"
install:
  pip: "pip install djangorestframework"
---

Django REST Framework, usually shortened to DRF, is how most Django projects build JSON APIs. A serializer describes the fields of a model, a viewset implements list, create, update, and delete, and a router wires up the URLs. Authentication, permissions, throttling, and pagination are all included.

The browsable API, an HTML interface for every endpoint, is a nice touch while developing.

It has a lot of abstraction layers and can be slow compared with newer async frameworks. FastAPI and Django Ninja offer typed, faster alternatives, and many teams reach for them in new services. For Django applications with existing models and an admin, DRF remains an efficient path.
