---
name: Pillow
slug: pillow
rank: 70
language: python
description: The friendly fork of the Python Imaging Library, for opening, manipulating, and saving many image formats.
logo: https://github.com/python-pillow.png?size=96
website: https://python-pillow.org
github: python-pillow/Pillow
year: 2010
pricing: free
open_source: true
license: HPND
library_type: utility
tags: [images, imaging, python, graphics, formats]
frameworks: [django, flask, pytorch]
related_libraries: []
---

Pillow is what you reach for when you need to resize a thumbnail, crop a photo, convert PNG to JPEG, or draw text on an image in Python. It reads and writes dozens of formats and offers filters, transformations, and drawing tools.

It sits under much of the Python ecosystem. Django's image fields, matplotlib, and many machine learning pipelines call it, and it integrates with NumPy arrays.

For heavy computer vision, OpenCV is more capable, and for web-scale image processing, libvips is faster and uses less memory. Remember that decoding untrusted images is a security risk, so keep Pillow updated.
