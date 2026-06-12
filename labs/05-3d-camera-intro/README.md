# Lab 5: 3D Camera Controls, Perspective Projections, and Transformations

This directory contains the implementation of a basic **3D camera controls and transformations game**. In 3D graphics programming, rendering flat shapes on a screen requires a transformation pipeline: projecting 3D vertex coordinates from model/world space back to 2D viewports.

---

## 🎯 What You'll Learn
- Working with depth buffers (`GL_DEPTH_TEST`) to draw occluding polygons correctly.
- Setting up camera look-at vectors using `gluLookAt` parameters.
- Configuring perspective projections using field-of-view ($fovy$), aspect ratios, and clipping planes.
- Translating and rotating model coordinate systems using standard transformation matrices.

---

## 📂 Code Assignments
- **[3d_camera_game.py](file:///c:/Users/Abedi/Downloads/CSE423/labs/05-3d-camera-intro/3d_camera_game.py)**
  - An interactive 3D shooter game featuring orbital camera sweeps, first-person and third-person camera modes, checkered 3D grid floors, and coordinate translation updates.

---

## 📐 Mathematical Overview

### 🎥 The Transformation Pipeline
A vertex coordinate $\mathbf{v}$ goes through three key matrix transformations before rendering:
$$\mathbf{v}' = \mathbf{M}_{projection} \cdot \mathbf{M}_{view} \cdot \mathbf{M}_{model} \cdot \mathbf{v}$$

1. **Model Matrix ($\mathbf{M}_{model}$):** Translates, rotates, or scales the local model vertices into global world coordinates.
2. **View Matrix ($\mathbf{M}_{view}$):** Moves world coordinates relative to the camera position and looking directions. Setup using:
   `gluLookAt(eyeX, eyeY, eyeZ, centerX, centerY, centerZ, upX, upY, upZ)`
3. **Projection Matrix ($\mathbf{M}_{projection}$):** Defines the camera's viewing frustum (lens details), converting world coordinates to clip coordinates. Setup using:
   `gluPerspective(fovy, aspect, zNear, zFar)`

```mermaid
graph LR
    Model[Model Space] -->|M_model| World[World Space]
    World -->|M_view / gluLookAt| View[View Space]
    View -->|M_projection / gluPerspective| Clip[Clip Space]
    Clip -->|Perspective Divide| NDC[Normalized Device Coords]
```

---

## ⌨️ Interaction Controls

- **`w` / `s` Keys:** Translate player position forward / backward along the current look heading.
- **`a` / `d` Keys:** Rotate player coordinate yaw left / right.
- **Spacebar:** Fire a yellow tracking projectile block.
- **`c` Key:** Toggle auto-aim helper cheat mode.
- **`v` Key:** Toggle auto-aim tracking camera mode.
- **`r` Key:** Restart the game state.
- **LEFT / RIGHT Arrow Keys:** Rotate the camera orbitally around the scene center.
- **RIGHT Mouse Click:** Toggle between First-Person and Third-Person camera views.

---

## 🛑 Common Mistakes & Exam Tips

> [!CAUTION]
> **Common Mistake: Depth Buffer Clears**
> In 3D graphics, you must enable depth testing using `glEnable(GL_DEPTH_TEST)`. Symmetrically, when refreshing frames, you must clear the depth buffer: `glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)`. Forgetting to clear the depth buffer results in polygons rendering in random visual orders.

> [!TIP]
> **Exam Tip: Viewing Parameters**
> Make sure to memorize how the parameters of `gluLookAt` and `gluPerspective` map to coordinate systems:
> - `gluLookAt` requires three sets of coordinates: **Eye position** (camera location), **Center position** (what the camera is focusing on), and **Up vector** (what direction is "up" for the camera).
> - `gluPerspective` requires: **Field of view** ($fovy$ angle in degrees), **Aspect ratio** ($width / height$), **Near clipping plane**, and **Far clipping plane**.

---

## 🎓 Recommended Video Resources
- **OpenGL Pipeline Understanding:** [The Cherno — OpenGL Series](https://www.youtube.com/playlist?list=PLlrATfBNZ98foTJPJ_Ev03o2oq3-GGOS2) (Tier 3)
- **Transformations & Lighting Reference:** [LearnOpenGL transformations guide](https://learnopengl.com) (Tier 3)
