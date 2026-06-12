# 🖥️ CSE423: Computer Graphics Interactive Learning Hub
> A visually rich, interactive, and academically responsible educational workspace for BRAC University's CSE423 (Computer Graphics) course using Python, PyOpenGL, and interactive WebGL/Canvas visualizers.

[![GitHub license](https://img.shields.io/github/license/ZaynulAbedinMiah/cse423-computer-graphics?color=blue)](file:///c:/Users/Abedi/Downloads/CSE423/LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/ZaynulAbedinMiah/cse423-computer-graphics?style=flat)](https://github.com/ZaynulAbedinMiah/cse423-computer-graphics/stargazers)
[![GitHub last commit](https://img.shields.io/github/last-commit/ZaynulAbedinMiah/cse423-computer-graphics)](https://github.com/ZaynulAbedinMiah/cse423-computer-graphics/commits/main)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?hide_repo_select=true&ref=main&repo=ZaynulAbedinMiah/cse423-computer-graphics)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ZaynulAbedinMiah/cse423-computer-graphics/blob/main/cse423_opengl_lab_reference.ipynb)

---

> [!WARNING]  
> ### ⚖️ Academic Integrity — Read First
> This repository is strictly for **learning, self-study, and conceptual reference**. If you are currently taking CSE423 at BRAC University, do **not** copy-paste or directly submit any code from this workspace. Instructors use plagiarism detection systems like **Stanford MOSS** and automated checks. 
> Study the concepts, play with the visualizers, then close the tab and write your own implementation. See [ACADEMIC_INTEGRITY.md](file:///c:/Users/Abedi/Downloads/CSE423/ACADEMIC_INTEGRITY.md) for detailed guidelines.

---

## 📽️ Interactive Demos Montage
*(A 30-second animated montage showing the interactive pixel-grid lines, circle-drawing, clipping, and Phong specular reflections will be captured and placed here).*

![Montage Placeholder](file:///c:/Users/Abedi/Downloads/CSE423/docs/assets/montage.gif)

---

## 🧭 Table of Contents
1. [🚀 Run in 30 Seconds](#-run-in-30-seconds)
2. [🗺️ Learning Roadmap](#%EF%B8%8F-learning-roadmap)
3. [📂 Repository Structure](#-repository-structure)
4. [🌐 Live Interactive Web Visualizers](#-live-interactive-web-visualizers)
5. [📚 Course Syllabus & Formulas](#-course-syllabus--formulas)
6. [🛠️ Local Setup and Configuration](#%EF%B8%8F-local-setup-and-configuration)
7. [🎓 External Resource Index](#-external-resource-index)

---

## 🚀 Run in 30 Seconds

### Run Interactive Web Demos (Zero Setup)
All graphics visualizers (rasterization, clipping, 3D matrices, lighting models) are hosted on GitHub Pages. No dependencies, no compilation, pure browser rendering.

👉 **[Launch Interactive Web Visualizers](https://ZaynulAbedinMiah.github.io/cse423-computer-graphics/)**

---

### Run PyOpenGL Python Labs (Reproducible)
1. **Clone the repository:**
   ```bash
   git clone https://github.com/ZaynulAbedinMiah/cse423-computer-graphics.git
   cd cse423-computer-graphics
   ```
2. **Install pinned dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Execute a lab example (e.g. Lab 1 house and rain simulation):**
   ```bash
   python labs/01-basic-drawing/main_house_rain.py
   ```

---

## 🗺️ Learning Roadmap
1. **Foundations First:** Read the introductory tutorials in [RESOURCES.md](file:///c:/Users/Abedi/Downloads/CSE423/RESOURCES.md) and set up PyOpenGL with pygame/glut.
2. **Interactive Visualizers:** Play with the web demos under `/docs` to see exactly how pixels are plotted for lines and circles step-by-step.
3. **Write from Scratch:** Study the mathematical derivations in `/labs` and the [CHEATSHEET.md](file:///c:/Users/Abedi/Downloads/CSE423/CHEATSHEET.md) formulas, then implement your own assignment solution.

---

## 📂 Repository Structure

- **[docs/](file:///c:/Users/Abedi/Downloads/CSE423/docs/)** - The GitHub Pages static website hosting the interactive JavaScript rendering engines.
- **[labs/](file:///c:/Users/Abedi/Downloads/CSE423/labs/)** - Refactored Python PyOpenGL lab submissions, with detailed markdown writeups mapping equations and inputs.
- **[final-project/](file:///c:/Users/Abedi/Downloads/CSE423/final-project/)** - Complete source code and assets for the 3D Motherboard Core Defense game.
- **[CHEATSHEET.md](file:///c:/Users/Abedi/Downloads/CSE423/CHEATSHEET.md)** - Mathematical reference listing DDA, Bresenham, Midpoint, shearing, perspective, and Phong equations.
- **[RESOURCES.md](file:///c:/Users/Abedi/Downloads/CSE423/RESOURCES.md)** - Sorted, tiered playlists containing lectures, problem-solving, and foundation guides.
- **[AGENTS.md](file:///c:/Users/Abedi/Downloads/CSE423/AGENTS.md)** - Guidelines for AI developers and contributors.

---

## 🌐 Live Interactive Web Visualizers
These browser-based demos are pure client-side applications built with HTML Canvas (for 2D algorithms) and Three.js (for 3D projections and shading).

1. **Line Drawing Visualizer:** Adjust endpoints to watch DDA vs. Bresenham/Midpoint draw pixels step-by-step.
2. **Circle Drawing Visualizer:** See 8-way symmetry in action by drawing midpoint circles on a coordinate grid.
3. **Line Clipping Visualizer:** Input window boundaries and clip lines using Cohen-Sutherland and Cyrus-Beck.
4. **2D/3D Transformations Matrix Visualizer:** Apply rotation, translation, scaling, and shearing, and watch the matrix calculations happen live.
5. **Color Models Space:** Compare RGB, CMYK, and HSV side-by-side.
6. **Phong Illumination Shading:** Tweak ambient, diffuse, and specular constants to see lighting change on a 3D sphere.
7. **Curve Editor:** Graph Hermite and Bezier curves using interactive coordinate handles.

---

## 🤝 Acknowledgements
Gratefully built on the teaching and curriculum of the **CSE423 (Computer Graphics)** faculty at **BRAC University**:
- **Shakir Rouf**
- **Samiur Rahman**
- **Nazmus Sakib Ahmed**
