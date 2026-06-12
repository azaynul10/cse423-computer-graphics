# Educational reference only. Do not submit as your own. See ACADEMIC_INTEGRITY.md.
# ==============================================================================
# CSE423: Computer Graphics (BRAC University)
# Lab 03 - Midpoint Circle Algorithm (8-Way Symmetry)
# ==============================================================================
# Features:
#   - Interactive circle drawer using custom midpoint math.
#   - Implements the 8-Way Symmetry plotting technique to draw a complete circle
#     by only computing coordinates for a single octant (45 degrees).
#   - Interaction:
#     - LEFT CLICK: Spawns concentric circles centered at the click position.
#     - RIGHT CLICK: Clear all circles on the screen.
# ==============================================================================

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

# Window configuration
WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500

# Store list of active circles: {'x': center_x, 'y': center_y, 'r': radius, 'color': (R, G, B)}
circles = []

# ==============================================================================
# MIDPOINT CIRCLE ALGORITHM & 8-WAY SYMMETRY
# ==============================================================================

def plot_symmetry_points(cx, cy, x, y):
    """Plots eight symmetric pixels on the circle circumference based on (x, y)."""
    glBegin(GL_POINTS)
    # Octant 1 & 2 (Zone 0 & 1)
    glVertex2f(cx + x, cy + y)
    glVertex2f(cx - x, cy + y)
    glVertex2f(cx + x, cy - y)
    glVertex2f(cx - x, cy - y)
    
    # Octant 3 & 4 (Zone 2 & 3)
    glVertex2f(cx + y, cy + x)
    glVertex2f(cx - y, cy + x)
    glVertex2f(cx + y, cy - x)
    glVertex2f(cx - y, cy - x)
    glEnd()

def draw_circle_midpoint(cx, cy, r):
    """Draws a circle centered at (cx, cy) with radius r using Midpoint Circle algorithm."""
    x = 0
    y = r
    d = 1 - r  # Initial decision parameter (using 5/4 - r approximation)
    
    plot_symmetry_points(cx, cy, x, y)
    
    while x < y:
        x += 1
        if d < 0:
            # Choose East pixel
            d = d + 2 * x + 3
        else:
            # Choose South-East pixel
            y -= 1
            d = d + 2 * (x - y) + 5
        plot_symmetry_points(cx, cy, x, y)

# ==============================================================================
# DISPLAY & USER INTERACTION
# ==============================================================================

def display():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    # Draw all stored circles
    for circle in circles:
        glColor3f(*circle['color'])
        draw_circle_midpoint(circle['x'], circle['y'], circle['r'])
        
    glutSwapBuffers()

def mouse_listener(button, state, x, y):
    global circles
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        # Convert window to OpenGL space
        opengl_y = WINDOW_HEIGHT - y
        
        # Generate random color for this click's set of circles
        color = (random.uniform(0.4, 1.0), random.uniform(0.4, 1.0), random.uniform(0.4, 1.0))
        
        # Spawn concentric circles (different radii)
        for r_offset in [20, 40, 60, 80]:
            circles.append({
                'x': x,
                'y': opengl_y,
                'r': r_offset,
                'color': color
            })
        glutPostRedisplay()
        
    elif button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        # Clear screen
        circles.clear()
        print("Screen cleared!")
        glutPostRedisplay()

def setup_projection():
    glViewport(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, WINDOW_WIDTH, 0.0, WINDOW_HEIGHT, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Midpoint Circle Drawing (8-Way Symmetry)")
    setup_projection()
    glutDisplayFunc(display)
    glutMouseFunc(mouse_listener)
    glutMainLoop()

if __name__ == "__main__":
    main()
