# Lab 1: Basic OpenGL Drawing, Callbacks, and Animations

Welcome to your first graphics programming lab! This folder contains files introducing basic 2D shapes, handling window coordinate mapping, registering callback handlers for keyboard and mouse events, and setting up real-time physics animations.

---

## 🎯 What You'll Learn
- How to initialize GLUT windows and set up orthographic projections using `glOrtho`.
- Coordinate mappings between window space (in pixels) and OpenGL clip space ($[-1, 1]$ range).
- Primitive drawing modes: `GL_POINTS`, `GL_LINES`, `GL_TRIANGLES`, and `GL_QUADS`.
- How to use the GLUT event loop to capture keyboard keys, arrow keys, and mouse clicks.
- Implementing simple animation steps inside `glutIdleFunc` callback handlers.

---

## 📂 Code Assignments
This folder includes the following executable files:

1. **[main_house_rain.py](file:///c:/Users/Abedi/Downloads/CSE423/labs/01-basic-drawing/main_house_rain.py)**
   - Draw a 2D house structure (roof, door, and frame) with animated rainfall skewing according to wind variables.
2. **[bouncing_balls.py](file:///c:/Users/Abedi/Downloads/CSE423/labs/01-basic-drawing/bouncing_balls.py)**
   - Bouncing particle simulation box where points collide against walls. Includes click-to-spawn features and blinking states.
3. **[intro_axes.py](file:///c:/Users/Abedi/Downloads/CSE423/labs/01-basic-drawing/intro_axes.py)**
   - Coordinate axis layout demonstrating primary drawing primitives and basic event listeners.

---

## ⌨️ Interaction Controls

### Custom House & Rain (`main_house_rain.py`)
- **`d` / `D` Key:** Shifts lighting parameters toward "daytime" (brightens background color).
- **`n` / `N` Key:** Shifts lighting parameters toward "nighttime" (darkens background color).
- **LEFT Arrow:** Skews falling rain drops towards the left (increases wind leftwards).
- **RIGHT Arrow:** Skews falling rain drops towards the right (increases wind rightwards).

### Bouncing Particles (`bouncing_balls.py`)
- **Right Click:** Spawns a new particle at your cursor coordinate with a randomized speed and color.
- **Left Click:** Toggles blinking (alternating draw frames).
- **Spacebar (` `):** Freezes / unfreezes particle velocities.
- **UP Arrow:** Increases speed multiplier.
- **DOWN Arrow:** Decreases speed multiplier.

---

## 💡 Key Concepts & Math

### Mapping Window Coordinates
When mouse events fire, GLUT returns the screen coordinate $(X_{window}, Y_{window})$ where the origin $(0, 0)$ is at the **top-left** corner of the window. However, OpenGL's coordinate origin is at the **bottom-left** or center, and ranges between $[-1.0, 1.0]$. 

To map a click at coordinate $(X, Y)$ on a $W \times H$ window back to OpenGL space $(x_{gl}, y_{gl})$:
$$x_{gl} = \frac{X - \frac{W}{2}}{\frac{W}{2}}$$
$$y_{gl} = \frac{\frac{H}{2} - Y}{\frac{H}{2}}$$

```python
def convert_coordinate(x, y):
    gl_x = (x - (WINDOW_WIDTH / 2.0)) / (WINDOW_WIDTH / 2.0)
    gl_y = (((WINDOW_HEIGHT / 2.0) - y) / (WINDOW_HEIGHT / 2.0))
    return gl_x, gl_y
```

---

## 🛑 Common Mistakes & Exam Tips

> [!CAUTION]
> **Common Mistake: Index Mismatch**
> When appending items dynamically to list structures inside mouse callbacks (such as particles), make sure to append to coordinates `p_x` and `p_y` symmetrically. Appending values twice to the same list will cause synchronization issues and lead to index errors.

> [!TIP]
> **Exam Tip: Keyboard Spacebar Registration**
> When checking for the spacebar key inside keyboard callback handlers, check against `b' '` (ASCII space character). Checking against an empty string `b''` will cause key events to be ignored.

---

## 🎓 Recommended Video Resources
Before writing your own assignment code, make sure to watch these playlists:
- **PyOpenGL Setup & Python Windowing:** [sentdex PyOpenGL Playlist](https://www.youtube.com/playlist?list=PLQVvvaa0QuDdfGpqjkEJSeWKGCP31__wD) (Tier 3)
- **Lab 1 OpenGL Introduction:** [Anika Tasnim — Intro to PyOpenGL](https://www.youtube.com/watch?v=hW10GzCorR4) (Tier 1)
