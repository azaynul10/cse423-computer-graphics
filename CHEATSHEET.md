# 📝 CSE423: Computer Graphics Formula Cheatsheet

A single-page reference sheet containing the mathematical formulas, equations, and transformation matrices of the BRAC University CSE423 curriculum.

---

## 🧭 1. Line Drawing Algorithms

### 1.1 Digital Differential Analyzer (DDA)
Given endpoints $(x_1, y_1)$ and $(x_2, y_2)$:
$$dx = x_2 - x_1, \quad dy = y_2 - y_1$$
$$\text{steps} = \max(|dx|, |dy|)$$
$$x_{increment} = \frac{dx}{\text{steps}}, \quad y_{increment} = \frac{dy}{\text{steps}}$$
$$x_{i+1} = x_i + x_{increment}, \quad y_{i+1} = y_i + y_{increment}$$

---

### 1.2 Midpoint Line Drawing (Slope $m \in [0, 1]$, Zone 0)
- **Implicit Equation:** $F(x, y) = dy \cdot x - dx \cdot y + c = 0$
- **Initial Decision Variable:**
  $$d_{init} = 2dy - dx$$
- **Step East ($E$):** If $d \le 0$:
  $$x_{i+1} = x_i + 1, \quad y_{i+1} = y_i$$
  $$d_{new} = d_{old} + 2dy$$
- **Step North-East ($NE$):** If $d > 0$:
  $$x_{i+1} = x_i + 1, \quad y_{i+1} = y_i + 1$$
  $$d_{new} = d_{old} + 2(dy - dx)$$

---

## ⭕ 2. Midpoint Circle Drawing (8-Way Symmetry)
- **Implicit Equation:** $F(x, y) = x^2 + y^2 - R^2 = 0$
- **Initial Decision Variable at $(0, R)$:**
  $$d_{init} = 1 - R \quad (\text{Integer approximation of } 1.25 - R)$$
- **Step East ($E$):** If $d < 0$:
  $$x_{i+1} = x_i + 1, \quad y_{i+1} = y_i$$
  $$d_{new} = d_{old} + 2x_i + 3$$
- **Step South-East ($SE$):** If $d \ge 0$:
  $$x_{i+1} = x_i + 1, \quad y_{i+1} = y_i - 1$$
  $$d_{new} = d_{old} + 2(x_i - y_i) + 5$$

---

## ✂️ 3. Line Clipping (Cohen-Sutherland Intersections)
For boundary lines ($x_{min}, x_{max}, y_{min}, y_{max}$), slope $m = \frac{y_2 - y_1}{x_2 - x_1}$:
- **Top Boundary ($y = y_{max}$):**
  $$x = x_1 + \frac{1}{m}(y_{max} - y_1)$$
- **Bottom Boundary ($y = y_{min}$):**
  $$x = x_1 + \frac{1}{m}(y_{min} - y_1)$$
- **Right Boundary ($x = x_{max}$):**
  $$y = y_1 + m(x_{max} - x_1)$$
- **Left Boundary ($x = x_{min}$):**
  $$y = y_1 + m(x_{min} - x_1)$$

---

## 📐 4. 2D Homogeneous Coordinate Transformations

### 4.1 Translation
$$\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & T_x \\ 0 & 1 & T_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}$$

### 4.2 Scaling
$$\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = \begin{bmatrix} S_x & 0 & 0 \\ 0 & S_y & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}$$

### 4.3 Rotation (Counter-Clockwise around Origin)
$$\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}$$

### 4.4 Shearing
- **X-Shear:**
  $$\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = \begin{bmatrix} 1 & Sh_x & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}$$
- **Y-Shear:**
  $$\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ Sh_y & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}$$

---

## 🎥 5. Projections (3D Coordinate Transformations)

### 5.1 Parallel (Orthographic) Projection Matrix
$$\mathbf{P}_{ortho} = \begin{bmatrix} \frac{2}{x_{max}-x_{min}} & 0 & 0 & -\frac{x_{max}+x_{min}}{x_{max}-x_{min}} \\ 0 & \frac{2}{y_{max}-y_{min}} & 0 & -\frac{y_{max}+y_{min}}{y_{max}-y_{min}} \\ 0 & 0 & -\frac{2}{z_{far}-z_{near}} & -\frac{z_{far}+z_{near}}{z_{far}-z_{near}} \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

### 5.2 Perspective Projection (CamerSpace View)
For focal length $d = \cot\left(\frac{fovy}{2}\right)$ and aspect ratio $a$:
$$\mathbf{P}_{persp} = \begin{bmatrix} \frac{d}{a} & 0 & 0 & 0 \\ 0 & d & 0 & 0 \\ 0 & 0 & \frac{z_{near}+z_{far}}{z_{near}-z_{far}} & \frac{2 z_{near} z_{far}}{z_{near}-z_{far}} \\ 0 & 0 & -1 & 0 \end{bmatrix}$$

---

## 🎨 6. Color Model Transformations

### 6.1 RGB to CMYK Conversion
Given RGB values in range $[0, 1]$:
$$K = 1 - \max(R, G, B)$$
$$C = \frac{1 - R - K}{1 - K}, \quad M = \frac{1 - G - K}{1 - K}, \quad Y = \frac{1 - B - K}{1 - K} \quad (\text{if } K < 1)$$
If $K = 1$: $C = M = Y = 0$.

---

## 💡 7. Phong Illumination Model
The intensity $I$ at a vertex is computed as the sum of ambient, diffuse, and specular reflections:
$$I = I_{ambient} + I_{diffuse} + I_{specular}$$
$$I = I_a k_a + I_d k_d (\mathbf{L} \cdot \mathbf{N}) + I_s k_s (\mathbf{R} \cdot \mathbf{V})^\alpha$$

Where:
- $I_a, I_d, I_s$: Intensities of ambient, diffuse, and specular light sources.
- $k_a, k_d, k_s$: Reflection coefficients of the material.
- $\mathbf{L}$: Normalized vector pointing to the light source.
- $\mathbf{N}$: Normalized surface normal vector.
- $\mathbf{H}$ (Halfway Vector approximation): $\mathbf{H} = \frac{\mathbf{L} + \mathbf{V}}{\|\mathbf{L} + \mathbf{V}\|}$.
- $\mathbf{R}$: Reflection vector $\mathbf{R} = 2(\mathbf{L} \cdot \mathbf{N})\mathbf{N} - \mathbf{L}$.
- $\mathbf{V}$: Normalized vector pointing to the viewer camera.
- $\alpha$: Material shininess coefficient (specular exponent).

---

## 📈 8. Parametric Curves & Splines

### 8.1 Cubic Bezier Curve (for $t \in [0, 1]$)
Given 4 control points $P_0, P_1, P_2, P_3$:
$$P(t) = (1-t)^3 P_0 + 3(1-t)^2 t P_1 + 3(1-t) t^2 P_2 + t^3 P_3$$

---

### 8.2 Cubic Hermite Spline (for $t \in [0, 1]$)
Given endpoints $P_0, P_1$ and tangent vectors $R_0, R_1$:
$$P(t) = H_0(t) P_0 + H_1(t) P_1 + H_2(t) R_0 + H_3(t) R_1$$
Where the blending Hermite functions are:
$$H_0(t) = 2t^3 - 3t^2 + 1$$
$$H_1(t) = -2t^3 + 3t^2$$
$$H_2(t) = t^3 - 2t^2 + t$$
$$H_3(t) = t^3 - t^2$$
