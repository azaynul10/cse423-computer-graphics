# Educational reference only. Do not submit as your own. See ACADEMIC_INTEGRITY.md.
# ==============================================================================
# CSE423: Computer Graphics (BRAC University)
# Lab 01 - Introductory PyOpenGL Axis, Shapes and Controller
# ==============================================================================
# Features:
#   - Draws primary axes, basic triangle, and square shapes.
#   - Renders a moving point ("ball") in coordinate space.
#   - Mouse interactions:
#     - LEFT CLICK: Relocate the moving ball to cursor coordinates.
#     - RIGHT CLICK: Toggle drawing of a helper coordinate point.
#   - Key Callback (keyboard_listener):
#     - W / S: Increase / decrease ball point size.
#   - Special Keys (special_key_listener):
#     - UP / DOWN Arrows: Speed up / slow down ball movement.
# ==============================================================================

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

# Globals
WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500
ball_x, ball_y = 0.0, 0.0
ball_speed = 0.01
ball_size = 4.0
new_point = False
click_x, click_y = 0.0, 0.0

def convert_coordinate(x, y):
    """Maps window coordinates to OpenGL's clip space (-1 to 1)."""
    gl_x = (x - (WINDOW_WIDTH / 2.0)) / (WINDOW_WIDTH / 2.0)
    gl_y = (((WINDOW_HEIGHT / 2.0) - y) / (WINDOW_HEIGHT / 2.0))
    return gl_x, gl_y

def draw_point(x, y, size, r, g, b):
    glPointSize(size)
    glColor3f(r, g, b)
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()

def draw_axes():
    """Draws coordinate grid axis lines."""
    glColor3f(0.3, 0.3, 0.3)
    glBegin(GL_LINES)
    # X Axis
    glVertex2f(-1.0, 0.0)
    glVertex2f(1.0, 0.0)
    # Y Axis
    glVertex2f(0.0, -1.0)
    glVertex2f(0.0, 1.0)
    glEnd()

def draw_shapes():
    """Draws static 2D shapes (triangle and square)."""
    # Triangle (Sky Blue)
    glColor3f(0.0, 0.6, 0.8)
    glBegin(GL_TRIANGLES)
    glVertex2f(-0.5, 0.5)
    glVertex2f(-0.2, 0.5)
    glVertex2f(-0.35, 0.8)
    glEnd()

    # Square (Light Cyan)
    glColor3f(0.2, 0.8, 0.8)
    glBegin(GL_QUADS)
    glVertex2f(0.2, 0.2)
    glVertex2f(0.5, 0.2)
    glVertex2f(0.5, 0.5)
    glVertex2f(0.2, 0.5)
    glEnd()

def keyboard_listener(key, x, y):
    global ball_size
    if key == b'w' or key == b'W':
        ball_size += 1.0
    elif key == b's' or key == b'S':
        if ball_size > 1.0:
            ball_size -= 1.0

def special_key_listener(key, x, y):
    global ball_speed
    if key == GLUT_KEY_UP:
        ball_speed += 0.005
    elif key == GLUT_KEY_DOWN:
        if ball_speed > 0.005:
            ball_speed -= 0.005

def mouse_listener(button, state, x, y):
    global ball_x, ball_y, new_point, click_x, click_y
    if state == GLUT_DOWN:
        gl_x, gl_y = convert_coordinate(x, y)
        if button == GLUT_LEFT_BUTTON:
            # Teleport ball to mouse click position
            ball_x, ball_y = gl_x, gl_y
        elif button == GLUT_RIGHT_BUTTON:
            # Mark click coordinate
            new_point = True
            click_x, click_y = gl_x, gl_y

def display():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    draw_axes()
    draw_shapes()
    
    # Render moving ball
    draw_point(ball_x, ball_y, ball_size, 1.0, 0.2, 0.2)
    
    # Draw helper point if right-clicked
    if new_point:
        draw_point(click_x, click_y, 8.0, 1.0, 1.0, 0.0)
        
    glutSwapBuffers()

def animate():
    global ball_x, ball_speed
    # Simple animation loop: move ball horizontally
    ball_x += ball_speed
    if ball_x > 1.0:
        ball_x = -1.0  # Reset position
    glutPostRedisplay()

def setup_projection():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-1.0, 1.0, -1.0, 1.0, -1.0, 1.0)
    glMatrixMode(GL_MODELVIEW)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Introductory Axes and Controls")
    setup_projection()
    glutDisplayFunc(display)
    glutIdleFunc(animate)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)
    glutMainLoop()

if __name__ == "__main__":
    main()
