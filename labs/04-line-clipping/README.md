# Lab 4: Line Clipping (Cohen-Sutherland Algorithm)

This folder contains the practical implementation of the **Cohen-Sutherland Line Clipping** algorithm. Clipping is a fundamental rendering process that removes parts of graphic objects outside the viewport boundaries to optimize performance.

---

## 🎯 What You'll Learn
- How viewports define coordinates of clipping windows.
- Region codes (outcodes) representing spatial positions of endpoints.
- Trivial Accept and Trivial Reject logical checks.
- Intersect calculations of line slopes against clipping window lines.

---

## 📂 Code Assignments
- **[clip_visualizer.py](file:///c:/Users/Abedi/Downloads/CSE423/labs/04-line-clipping/clip_visualizer.py)**
  - An interactive visualizer. Click and drag your mouse to draw a line segment. The program clips the line, drawing parts inside the window in GREEN and outside parts in RED.

---

## 📐 Mathematical Overview

### 🗺️ Outcode Regions
The clipping window boundaries ($x_{min}, x_{max}, y_{min}, y_{max}$) divide the 2D plane into 9 regions. Each region is assigned a 4-bit binary code `[Top, Bottom, Right, Left]`:

```
   1001 (Top-Left)   |   1000 (Top)   |   1010 (Top-Right)
---------------------|----------------|--------------------- y_max
   0001 (Left)       |   0000 (Inside)|   0010 (Right)
---------------------|----------------|--------------------- y_min
   0101 (Bottom-Left)|   0100 (Bottom)|   0110 (Bottom-Right)
                     |     x_min      |     x_max
```

- **Trivial Accept:** Both endpoints are `0000` (INSIDE).
  $$Code_1 \lor Code_2 == 0$$
- **Trivial Reject:** Both endpoints share an outside boundary.
  $$Code_1 \land Code_2 \neq 0$$

### ✂️ Intersection Equations
If a line cannot be trivially accepted or rejected, we compute its intersection with the boundary ($x_{boundary}$ or $y_{boundary}$). Given slope $m = \frac{y_2 - y_1}{x_2 - x_1}$:

- **For Top Boundary ($y = y_{max}$):**
  $$x = x_1 + \frac{x_2 - x_1}{y_2 - y_1} \cdot (y_{max} - y_1)$$
- **For Bottom Boundary ($y = y_{min}$):**
  $$x = x_1 + \frac{x_2 - x_1}{y_2 - y_1} \cdot (y_{min} - y_1)$$
- **For Right Boundary ($x = x_{max}$):**
  $$y = y_1 + \frac{y_2 - y_1}{x_2 - x_1} \cdot (x_{max} - x_1)$$
- **For Left Boundary ($x = x_{min}$):**
  $$y = y_1 + \frac{y_2 - y_1}{x_2 - x_1} \cdot (x_{min} - x_1)$$

---

## 🛑 Common Mistakes & Exam Tips

> [!CAUTION]
> **Common Mistake: Division by Zero**
> When computing intersections with Left or Right boundaries, make sure the line isn't vertical ($dx = 0$). Symmetrically, check for horizontal lines ($dy = 0$) when intersecting Top or Bottom boundaries. Division by zero will crash your rendering loop.

> [!TIP]
> **Exam Tip: Bitwise Operations**
> Trivial accept/reject tests rely on fast bitwise checks:
> - Trivial Accept is true only when $Code_1 \text{ OR } Code_2 = 0$.
> - Trivial Reject is true when $Code_1 \text{ AND } Code_2 \neq 0$.
> Make sure to memorize these operators for your exams!

---

## 🎓 Recommended Video Resources
- **Clipping Techniques Lecture:** [Topic: Clipping Techniques](https://www.youtube.com/watch?v=n6JHBiIiYUE) (Tier 1 / 2)
- **Apon Sir's Clipping Guide:** [Abid Jahan Apon — Computer Graphics (English Version)](https://www.youtube.com/playlist?list=PLhRm8DnB_rpa8SkYQOr2nOpgxYDZcnz6V) (Tier 1)
