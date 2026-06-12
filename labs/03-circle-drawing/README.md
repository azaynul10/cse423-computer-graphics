# Lab 3: Midpoint Circle Drawing Algorithm (8-Way Symmetry)

This directory contains the implementation of the **Midpoint Circle Drawing** algorithm. Circles exhibit a high degree of radial symmetry. By leveraging 8-way symmetry, we only need to compute coordinates for a single $45^\circ$ octant (from $x=0$ to $x=y$) and replicate those points across the remaining seven octants.

---

## 🎯 What You'll Learn
- Implicit mathematical definitions of a circle.
- How to derive the initial midpoint decision parameter $d_{init} = 1 - R$.
- Decision parameter updates based on whether the midpoint lies inside or outside the true circle radius.
- 8-Way symmetry mapping equations.

---

## 📂 Code Assignments
- **[midpoint_circle.py](file:///c:/Users/Abedi/Downloads/CSE423/labs/03-circle-drawing/midpoint_circle.py)**
  - An interactive canvas. Left-click anywhere to spawn colorful concentric circles centered at that pixel coordinate, drawn entirely using the custom midpoint circle loop. Right-click to clear.

---

## 📐 Mathematical Overview

A circle centered at $(0, 0)$ is defined by the implicit equation:
$$F(x, y) = x^2 + y^2 - R^2 = 0$$

Starting at coordinate $(0, R)$, we increment $x$ by 1 at each step. The next pixel is either East $E(x_p + 1, y_p)$ or South-East $SE(x_p + 1, y_p - 1)$. We evaluate $F(x, y)$ at the midpoint $M(x_p + 1, y_p - 0.5)$:

$$d_{init} = F(1, R - 0.5) = 1^2 + (R - 0.5)^2 - R^2 = 1.25 - R$$

In integer-based computer graphics, we drop the fractional component, yielding:
$$d_{init} = 1 - R$$

- If $d < 0$: The midpoint lies inside the circle boundary. We choose the East pixel $E$.
  $$d_{new} = d_{old} + 2x + 3$$
- If $d \ge 0$: The midpoint lies outside or on the circle boundary. We choose the South-East pixel $SE$, decrementing $y$ by 1.
  $$d_{new} = d_{old} + 2(x - y) + 5$$

### 🗺️ The 8-Way Symmetry
Once coordinate $(x, y)$ is calculated in the first octant, we plot the following eight points:

```mermaid
graph TD
    A[Octant coordinate: x, y] --> B1[cx + x, cy + y]
    A --> B2[cx - x, cy + y]
    A --> B3[cx + x, cy - y]
    A --> B4[cx - x, cy - y]
    A --> B5[cx + y, cy + x]
    A --> B6[cx - y, cy + x]
    A --> B7[cx + y, cy - x]
    A --> B8[cx - y, cy - x]
```

---

## 🛑 Common Mistakes & Exam Tips

> [!CAUTION]
> **Common Mistake: Loop Bounds**
> The midpoint circle loop must run strictly while $x < y$. If the loop runs beyond this boundary (e.g. while $y \ge 0$), the algorithm will redraw the same pixels repeatedly and distort the curvature of the circle.

> [!TIP]
> **Exam Tip: Initial Parameter Value**
> If asked to perform manual calculation steps during exams, remember that $d_{init} = 1 - R$ is an integer approximation. If using floats, the exact starting decision parameter is $1.25 - R$. Be sure to check which formulation your instructor prefers!

---

## 🎓 Recommended Video Resources
- **8-Way Symmetry Derivations:** [Midpoint circle algorithm tutorial](https://www.youtube.com/watch?v=Evk9-n0oyuA) (Tier 2)
- **BRACU Class Recording:** [Lab-03 class recording on YouTube](https://youtu.be/y87l8Xd-4zQ) (Tier 1)
