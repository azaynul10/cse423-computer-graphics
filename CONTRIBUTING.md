# 🤝 Contributing to CSE423 Graphics Hub

Thank you for choosing to contribute! This repository is designed as an open-source educational workspace. We welcome improvements, fixes, new conceptual explanations, and better visualizers.

---

## 🚦 Guidelines & Rules

### 1. ⚖️ Academic Integrity First
- Do **not** submit homework answers or direct solutions to active course assignments.
- Any code contributions must be designed as modular, reusable components or generic conceptual tutorials.
- All code files must retain the header warning comment pointing back to `ACADEMIC_INTEGRITY.md`.

### 2. 🌐 Web Demos Structure (docs/)
- Demos must remain pure client-side assets (static HTML/CSS/JS) with **zero compile steps**.
- Use vanilla HTML Canvas for 2D visualizers to ensure mathematics remain transparent.
- External dependencies (like Three.js) must be loaded dynamically using stable CDNs.

### 3. 🐍 Python Labs Structure (labs/)
- Ensure all Python files conform to PEP 8 standards.
- Pinned packages inside `requirements.txt` must only be modified if absolutely necessary for runtime compatibility.

---

## 🛠️ Contribution Workflow

1. **Fork the repository** and clone your fork locally:
   ```bash
   git clone https://github.com/your-username/cse423-computer-graphics.git
   ```
2. **Create a branch** for your feature:
   ```bash
   git checkout -b feature/amazing-new-visualizer
   ```
3. **Make your changes** and test them locally:
   - For web visualizers, serve locally: `python -m http.server 8000`.
   - For Python scripts, check compatibility with Python 3.10+.
4. **Commit your modifications** using clean, descriptive commit messages:
   ```bash
   git commit -m "Add midpoint ellipse companion lab script"
   ```
5. **Push your branch** to GitHub and open a **Pull Request**.
