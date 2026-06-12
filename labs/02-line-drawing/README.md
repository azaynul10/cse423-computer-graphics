# Lab 2: Midpoint Line Drawing Algorithm (MPL)

This folder contains the practical implementation of the **Midpoint Line Drawing (MPL)** algorithm. In graphics programming, drawing line segments pixel-by-pixel using only integer arithmetic is essential for performance, avoiding the floating-point calculations of the basic DDA algorithm.

---

## 🎯 What You'll Learn
- How the Midpoint Line algorithm decides which pixel to illuminate based on a decision parameter.
- The mathematical derivation of the decision parameter $d$, and its update steps ($incE$ and $incNE$).
- Coordinate mapping techniques to scale the algorithm from Zone 0 to any of the 8 octants.
- Interactive control architecture using PyOpenGL mouse clicks on custom coordinates.

---

## 📂 Code Assignments
- **[catch_diamonds_mpl.py](file:///c:/Users/Abedi/Downloads/CSE423/labs/02-line-drawing/catch_diamonds_mpl.py)**
  - A falling-diamond catch game. The catcher, diamonds, and HUD icons are drawn using the custom Midpoint Line Algorithm function (`draw_line_mpl`), checking slopes and converting coordinates across all 8 zones.

---

## 📐 Mathematical Overview

The Midpoint Line Algorithm evaluates the implicit equation of a line:
$$F(x, y) = dy \cdot x - dx \cdot y + c = 0$$

For a line in Zone 0 (where slope $m \in [0, 1]$), if we are at pixel $(x_p, y_p)$, the next pixel is either the East pixel $E(x_p + 1, y_p)$ or the North-East pixel $NE(x_p + 1, y_p + 1)$. We evaluate $F(x, y)$ at the midpoint $M(x_p + 1, y_p + 0.5)$:

$$d_{init} = F(x_p + 1, y_p + 0.5) = 2dy - dx$$

- If $d \le 0$: The midpoint is above the line. We choose $E$. The decision parameter updates as:
  $$d_{new} = d_{old} + 2dy$$
- If $d > 0$: The midpoint is below the line. We choose $NE$. The decision parameter updates as:
  $$d_{new} = d_{old} + 2(dy - dx)$$

### 🗺️ The 8-Zone Mapping
To draw lines of any slope in any direction, we map coordinates from the target octant into Zone 0 ($0 \le dy \le dx$), run the algorithm, and revert the coordinates back before plotting.

| Zone | Condition | Mapping to Zone 0 $(x_0, y_0)$ | Reverting from Zone 0 $(x, y)$ |
| :--- | :--- | :--- | :--- |
| **Zone 0** | $dx \ge 0, dy \ge 0, \|dx\| \ge \|dy\|$ | $(x, y)$ | $(x_0, y_0)$ |
| **Zone 1** | $dx \ge 0, dy \ge 0, \|dx\| < \|dy\|$ | $(y, x)$ | $(y_0, x_0)$ |
| **Zone 2** | $dx < 0, dy \ge 0, \|dx\| < \|dy\|$ | $(y, -x)$ | $(-y_0, x_0)$ |
| **Zone 3** | $dx < 0, dy \ge 0, \|dx\| \ge \|dy\|$ | $(-x, y)$ | $(-x_0, y_0)$ |
| **Zone 4** | $dx < 0, dy < 0, \|dx\| \ge \|dy\|$ | $(-x, -y)$ | $(-x_0, -y_0)$ |
| **Zone 5** | $dx < 0, dy < 0, \|dx\| < \|dy\|$ | $(-y, -x)$ | $(-y_0, -x_0)$ |
| **Zone 6** | $dx \ge 0, dy < 0, \|dx\| < \|dy\|$ | $(-y, x)$ | $(y_0, -x_0)$ |
| **Zone 7** | $dx \ge 0, dy < 0, \|dx\| \ge \|dy\|$ | $(x, -y)$ | $(x_0, -y_0)$ |

---

## 🛑 Common Mistakes & Exam Tips

> [!CAUTION]
> **Common Mistake: Reversal Mismatches**
> When writing conversions, ensure that `convert_from_zone0` matches `convert_to_zone0` identically in reverse. For instance, in Zone 2, $(x, y) \to (y, -x)$ mapping means that mapping back must map $(x_0, y_0) \to (-y_0, x_0)$. Getting signs swapped or variables transposed results in line segments drawing in the wrong directions.

> [!TIP]
> **Exam Tip: Midpoint vs. Bresenham**
> While both algorithms run on integer math, the Midpoint Line algorithm evaluates the line equation relative to a midpoint coordinate, whereas Bresenham traces error terms relative to the true line intercept. However, they yield identical pixel choices.

---

## 🎓 Recommended Video Resources
- **Apon Sir's DDA & MPL Lecture:** [Abid Jahan Apon — Computer Graphics (English Version)](https://www.youtube.com/playlist?list=PLhRm8DnB_rpa8SkYQOr2nOpgxYDZcnz6V) (Tier 1)
- **Step-by-Step Octant Conversions:** [Bresenham line step-by-step tutorial](https://www.youtube.com/watch?v=CceepU1vIKo) (Tier 2)
- **BRACU Lab Assignment Walkthrough:** [Anika Tasnim — Assignment 1 Intro](https://www.youtube.com/watch?v=hW10GzCorR4) (Tier 1)
