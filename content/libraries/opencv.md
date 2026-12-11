---
name: OpenCV
slug: opencv
rank: 80
language: cpp
description: Comprehensive open-source computer vision library with algorithms for image processing, object detection, and video analysis, with Python bindings.
logo: https://github.com/opencv.png?size=96
website: https://opencv.org
github: opencv/opencv
year: 2000
pricing: free
open_source: true
license: Apache-2.0
library_type: other
tags: [computer-vision, image-processing, c-plus-plus, python, video]
frameworks: [pytorch, tensorflow]
related_libraries: []
---

OpenCV has been the standard toolbox for computer vision since Intel started it in 2000. It handles reading cameras and video files, filtering, edge detection, feature matching, camera calibration, and classic object detection, with fast C++ code and bindings for Python, Java, and JavaScript.

Even in the era of deep learning, you will find it everywhere for preprocessing images, drawing results, and running models through its DNN module.

The API is large and sometimes inconsistent, and color channel order (BGR rather than RGB) trips up newcomers. Combine it with PyTorch or ONNX Runtime for modern models. It remains the baseline library for anything involving cameras.
