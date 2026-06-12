# Educational reference only. Do not submit as your own. See ACADEMIC_INTEGRITY.md.
# ==============================================================================
# CSE423: Computer Graphics (BRAC University)
# Lab 01 - Task 1: Custom House and Rain Simulation
# ==============================================================================
# Features:
#   - Draws a 2D house structure using GL_TRIANGLES
#   - Renders animated falling rain lines with collision resets
#   - Key Callback (keyboard_1):
#     - 'd': Toggle/shift environment colors from Night -> Day
#     - 'n': Toggle/shift environment colors from Day -> Night
#   - Special Keys (special_keys_1):
#     - LEFT Arrow: Shift rain angle to the left (increases wind speed leftward)
#     - RIGHT Arrow: Shift rain angle to the right (increases wind speed rightward)
# ==============================================================================

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

# Window configurations
WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500

# Simulation states
rain_x = []
rain_y = []
wind = 0.0
day_time = 0.0  # Background color parameter (0.0 = black/night, 1.0 = white/day)

# Pre-populate rain coordinates
for i in range(120):
    rain_x.append(random.randint(0, WINDOW_WIDTH))
    rain_y.append(random.randint(0, WINDOW_HEIGHT))

def draw_house_structure():
    """Draws a 2D house structure composed of standard primitives."""
    # Main house body (brown base using two triangles to form a rectangle)
    glColor3f(0.6, 0.4, 0.2)
    glBegin(GL_TRIANGLES)
    glVertex2f(100, 50)
    glVertex2f(400, 50)
    glVertex2f(400, 250)
    
    glVertex2f(100, 50)
    glVertex2f(400, 250)
    glVertex2f(100, 250)
    glEnd()

    # House roof (dark grey triangle)
    glColor3f(0.2, 0.2, 0.2)
    glBegin(GL_TRIANGLES)
    glVertex2f(80, 250)
    glVertex2f(420, 250)
    glVertex2f(250, 400)
    glEnd()
    
    # Entrance door (light brown door using two triangles)
    glColor3f(0.8, 0.5, 0.3)
    glBegin(GL_TRIANGLES)
    glVertex2f(150, 50)
    glVertex2f(220, 50)
    glVertex2f(220, 160)
    
    glVertex2f(150, 50)
    glVertex2f(220, 160)
    glVertex2f(150, 160)
    glEnd()
    
    # Window (sky blue window using two triangles)
    glColor3f(0.4, 0.8, 0.9)
    glBegin(GL_TRIANGLES)
    glVertex2f(280, 120)
    glVertex2f(350, 120)
    glVertex2f(350, 190)
    
    glVertex2f(280, 120)
    glVertex2f(350, 190)
    glVertex2f(280, 190)
    glEnd()

def render_rain():
    """Plots lines representing rain drops, influenced by wind variables."""
    if day_time > 0.5:
        glColor3f(0.1, 0.1, 0.9)  # Darker blue rain during daytime
    else:
        glColor3f(0.9, 0.9, 0.9)  # Light grey rain during nighttime
        
    glBegin(GL_LINES)
    for i in range(len(rain_x)):
        curr_x = rain_x[i]
        curr_y = rain_y[i]
        glVertex2f(curr_x, curr_y)
        # Shift endpoint x based on wind speed to skew lines
        glVertex2f(curr_x - (wind * 15), curr_y + 15)
    glEnd()

def display_task1():
    # Update clear color dynamically based on day_time variable
    glClearColor(day_time, day_time, day_time, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    draw_house_structure()
    render_rain()
    glutSwapBuffers()

def animate_task1():
    global wind
    # Move rain downwards, adjust boundaries
    for j in range(len(rain_y)):
        rain_y[j] -= 3
        rain_x[j] += wind
        # Reset rain coordinate if it hits floor
        if rain_y[j] < 0:
            rain_y[j] = WINDOW_HEIGHT
            if wind < 0:
                rain_x[j] = random.randint(0, WINDOW_WIDTH + 100)
            elif wind > 0:
                rain_x[j] = random.randint(-100, WINDOW_WIDTH)
            else:
                rain_x[j] = random.randint(0, WINDOW_WIDTH)
    glutPostRedisplay()

def special_keys_1(key, x, y):
    global wind
    if key == GLUT_KEY_LEFT:
        wind -= 0.05
    elif key == GLUT_KEY_RIGHT:
        wind += 0.05

def keyboard_1(key, x, y):
    global day_time
    if key == b'd' or key == b'D':
        if day_time < 1.0:
            day_time += 0.05
    elif key == b'n' or key == b'N':
        if day_time > 0.0:
            day_time -= 0.05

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
    glutCreateWindow(b"Task 1: Custom House and Rain")
    setup_projection()
    glutDisplayFunc(display_task1)
    glutIdleFunc(animate_task1)
    glutSpecialFunc(special_keys_1)
    glutKeyboardFunc(keyboard_1)
    glutMainLoop()

if __name__ == "__main__":
    main()
