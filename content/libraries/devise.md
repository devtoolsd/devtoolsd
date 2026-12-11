---
name: Devise
slug: devise
rank: 62
language: ruby
description: Flexible authentication solution for Rails based on Warden, with modules for registration, password reset, confirmation, and more.
logo: https://github.com/heartcombo.png?size=96
website: https://github.com/heartcombo/devise
github: heartcombo/devise
year: 2009
pricing: free
open_source: true
license: MIT
library_type: other
tags: [authentication, rails, ruby, warden, sessions]
frameworks: [rails]
related_libraries: [sidekiq]
---

Devise gives a Rails application sign-up, login, password reset, email confirmation, and account locking by adding modules to a model. For many apps it is the first gem installed after Rails itself, and it has been maintained for over fifteen years.

It integrates with OmniAuth for social login and can be customized through generated views and controllers.

It is a large engine with many conventions, and some developers find it hard to bend. Rails 8 now generates a simple authentication scaffold, which is enough for plain needs. For complex requirements, such as SSO or multi-tenancy, evaluate hosted identity services alongside it.
