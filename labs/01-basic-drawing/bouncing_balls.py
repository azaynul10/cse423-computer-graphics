# Educational reference only. Do not submit as your own. See ACADEMIC_INTEGRITY.md.
# ==============================================================================
# CSE423: Computer Graphics (BRAC University)
# Lab 01 - Task 2: Separate Bouncing & Blinking Particles Box
# ==============================================================================
# Features:
#   - Plots dynamic bouncing points on a 500x500 viewport box.
#   - Mouse Callbacks:
#     - RIGHT CLICK: Spawn a new particle at cursor position with random color.
#     - LEFT CLICK: Toggle particle blinking mode.
#   - Key Callbacks (keyboard):
#     - Spacebar (' '): Freeze/Unfreeze particle animations.
#   - Special Keys (special_keys):
#     - UP Arrow: Increase particle speed multiplier.
#     - DOWN Arrow: Decrease particle speed multiplier.
# ==============================================================================

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

# Window configuration
WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500

# Particle states
p_x = []
p_y = []
p_dx = []
p_dy = []
p_r = []
p_g = []
p_b = []

movement_multiplier = 1.0
is_blinking = False
is_frozen = False
frame_counter = 0
show_colors = True

def display_task2():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    glPointSize(6.0)
    glBegin(GL_POINTS)
    for k in range(len(p_x)):
        # Toggle blinking colors using frame ticks
        if is_blinking and not show_colors:
            glColor3f(0.0, 0.0, 0.0)  # Hide color (black out)
        else:
            glColor3f(p_r[k], p_g[k], p_b[k])
        glVertex2f(p_x[k], p_y[k])
    glEnd()
    glutSwapBuffers()

def animate_task2():
    global frame_counter, show_colors
    if not is_frozen:
        # Update blinking frame counter
        if is_blinking:
            frame_counter += 1
            if frame_counter > 30:
                show_colors = not show_colors
                frame_counter = 0
        else:
            show_colors = True
            
        # Update positions & handle wall collisions
        for idx in range(len(p_x)):
            p_x[idx] += (p_dx[idx] * movement_multiplier)
            p_y[idx] += (p_dy[idx] * movement_multiplier)
            
            # Boundary checks (Wall rebound)
            if p_x[idx] <= 0 or p_x[idx] >= WINDOW_WIDTH:
                p_dx[idx] = -p_dx[idx]
            if p_y[idx] <= 0 or p_y[idx] >= WINDOW_HEIGHT:
                p_dy[idx] = -p_dy[idx]
                
    glutPostRedisplay()

def mouse_task2(button, state, x, y):
    global is_blinking
    if not is_frozen:
        if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
            opengl_y = WINDOW_HEIGHT - y
            p_x.append(x)
            p_y.append(opengl_y)
            p_r.append(random.uniform(0.1, 1.0))
            p_g.append(random.uniform(0.1, 1.0))
            p_b.append(random.uniform(0.1, 1.0))
            
            # Choose random diagonal trajectory speeds
            dir_options = [-1.5, 1.5]
            p_dx.append(random.choice(dir_options))
            p_dy.append(random.choice(dir_options))
            
        elif button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
            is_blinking = not is_blinking

def special_keys_2(key, x, y):
    global movement_multiplier
    if not is_frozen:
        if key == GLUT_KEY_UP:
            movement_multiplier += 0.25
        elif key == GLUT_KEY_DOWN:
            if movement_multiplier > 0.25:
                movement_multiplier -= 0.25

def keyboard_2(key, x, y):
    global is_frozen
    # Check for spacebar key
    if key == b' ':
        is_frozen = not is_frozen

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
    glutCreateWindow(b"Task 2: Bouncing Particles Box")
    setup_projection()
    glutDisplayFunc(display_task2)
    glutIdleFunc(animate_task2)
    glutMouseFunc(mouse_task2)
    glutSpecialFunc(special_keys_2)
    glutKeyboardFunc(keyboard_2)
    glutMainLoop()

if __name__ == "__main__":
    main()
