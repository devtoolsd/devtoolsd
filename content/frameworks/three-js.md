---
name: three.js
slug: three-js
rank: 82
language: javascript
description: Most popular JavaScript library for 3D graphics on the web, wrapping WebGL and WebGPU with scenes, cameras, and materials.
website: https://threejs.org
github: mrdoob/three.js
year: 2010
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [3d, webgl, webgpu, graphics, javascript]
related_frameworks: [phaser, react]
features:
  - "Scene graph, cameras, lights, and materials"
  - "WebGL renderer and a growing WebGPU renderer"
  - "Loaders for glTF and other 3D formats"
  - "React Three Fiber for declarative React use"
install:
  npm: "npm install three"
---

three.js hides the verbose parts of WebGL behind a friendly scene graph. You create a scene, add a mesh with geometry and a material, set up a camera and lights, and render. It is the engine behind a large number of interactive product pages, data visualizations, and creative experiments.

The ecosystem is rich. React Three Fiber lets you build scenes with React components, and loaders support glTF models from Blender and other tools. A WebGPU renderer is maturing.

It is a library, not a full engine, so physics, UI, and game loops need other packages. The learning curve of 3D math is real. If you want to put interactive 3D on a website, it is the default starting point.
