# Educational reference only. Do not submit as your own. See ACADEMIC_INTEGRITY.md.
# ==============================================================================
# CSE423: Computer Graphics (BRAC University)
# Lab 04 - Line Clipping: Cohen-Sutherland Algorithm
# ==============================================================================
# Features:
#   - Interactive line clipping visualizer.
#   - Implements the Cohen-Sutherland outcode region checking algorithm:
#     - Defines outcode bits for Top, Bottom, Right, Left.
#     - Iteratively clips line segments against window boundaries.
#   - Interaction:
#     - LEFT CLICK & DRAG: Draw a line segment.
#     - The visualizer draws the accepted (inside) segment in GREEN and the
#       rejected (outside) portions in RED.
# ==============================================================================

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# Window configuration
WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500

# Clipping window boundaries (Viewport clipping box)
X_MIN, X_MAX = 120.0, 380.0
Y_MIN, Y_MAX = 120.0, 380.0

# Region codes (Outcodes)
INSIDE = 0  # 0000
LEFT = 1    # 0001
RIGHT = 2   # 0010
BOTTOM = 4  # 0100
TOP = 8     # 1000

# Interactive line endpoints
line_start_x, line_start_y = 50.0, 50.0
line_end_x, line_end_y = 450.0, 450.0
is_drawing = False

# ==============================================================================
# COHEN-SUTHERLAND ALGORITHM IMPLEMENTATION
# ==============================================================================

def compute_outcode(x, y):
    """Computes the 4-bit region code (outcode) for coordinate (x, y)."""
    code = INSIDE
    if x < X_MIN:
        code |= LEFT
    elif x > X_MAX:
        code |= RIGHT
    if y < Y_MIN:
        code |= BOTTOM
    elif y > Y_MAX:
        code |= TOP
    return code

def cohen_sutherland_clip(x1, y1, x2, y2):
    """Clips a line segment from (x1, y1) to (x2, y2) against window boundaries.
    Returns (accept, cx1, cy1, cx2, cy2)."""
    code1 = compute_outcode(x1, y1)
    code2 = compute_outcode(x2, y2)
    accept = False
    
    cx1, cy1, cx2, cy2 = x1, y1, x2, y2
    
    while True:
        # If both endpoints are inside (Trivial Accept)
        if (code1 == 0) and (code2 == 0):
            accept = True
            break
        # If both endpoints share an outside region (Trivial Reject)
        elif (code1 & code2) != 0:
            break
        # Line needs clipping: choose an outside endpoint
        else:
            x, y = 0.0, 0.0
            outcode_out = code1 if code1 != 0 else code2
            
            # Find intersection point using slope equations:
            # y = y1 + m * (x - x1)
            # x = x1 + (1/m) * (y - y1)
            if outcode_out & TOP:
                x = cx1 + (cx2 - cx1) * (Y_MAX - cy1) / (cy2 - cy1)
                y = Y_MAX
            elif outcode_out & BOTTOM:
                x = cx1 + (cx2 - cx1) * (Y_MIN - cy1) / (cy2 - cy1)
                y = Y_MIN
            elif outcode_out & RIGHT:
                y = cy1 + (cy2 - cy1) * (X_MAX - cx1) / (cx2 - cx1)
                x = X_MAX
            elif outcode_out & LEFT:
                y = cy1 + (cy2 - cy1) * (X_MIN - cx1) / (cx2 - cx1)
                x = X_MIN
                
            # Replace the outside point with intersection point
            if outcode_out == code1:
                cx1, cy1 = x, y
                code1 = compute_outcode(cx1, cy1)
            else:
                cx2, cy2 = x, y
                code2 = compute_outcode(cx2, cy2)
                
    return accept, cx1, cy1, cx2, cy2

# ==============================================================================
# DISPLAY & INTERACTION
# ==============================================================================

def draw_clipping_window():
    """Draws the boundaries of the clipping window in grey."""
    glColor3f(0.5, 0.5, 0.5)
    glLineWidth(2.0)
    glBegin(GL_LINE_LOOP)
    glVertex2f(X_MIN, Y_MIN)
    glVertex2f(X_MAX, Y_MIN)
    glVertex2f(X_MAX, Y_MAX)
    glVertex2f(X_MIN, Y_MAX)
    glEnd()

def display():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    draw_clipping_window()
    
    # Clip the line segment
    accept, cx1, cy1, cx2, cy2 = cohen_sutherland_clip(
        line_start_x, line_start_y, line_end_x, line_end_y
    )
    
    glLineWidth(3.0)
    if accept:
        # 1. Draw rejected/clipped portions in RED
        glColor3f(1.0, 0.2, 0.2)
        glBegin(GL_LINES)
        # Start portion
        glVertex2f(line_start_x, line_start_y)
        glVertex2f(cx1, cy1)
        # End portion
        glVertex2f(cx2, cy2)
        glVertex2f(line_end_x, line_end_y)
        glEnd()
        
        # 2. Draw accepted/inside portion in GREEN
        glColor3f(0.2, 1.0, 0.2)
        glBegin(GL_LINES)
        glVertex2f(cx1, cy1)
        glVertex2f(cx2, cy2)
        glEnd()
    else:
        # Entire line rejected (Draw full line in RED)
        glColor3f(1.0, 0.2, 0.2)
        glBegin(GL_LINES)
        glVertex2f(line_start_x, line_start_y)
        glVertex2f(line_end_x, line_end_y)
        glEnd()
        
    glutSwapBuffers()

def mouse_click(button, state, x, y):
    global line_start_x, line_start_y, line_end_x, line_end_y, is_drawing
    if button == GLUT_LEFT_BUTTON:
        if state == GLUT_DOWN:
            opengl_y = WINDOW_HEIGHT - y
            line_start_x, line_start_y = float(x), float(opengl_y)
            line_end_x, line_end_y = float(x), float(opengl_y)
            is_drawing = True
        elif state == GLUT_UP:
            is_drawing = False

def mouse_drag(x, y):
    global line_end_x, line_end_y
    if is_drawing:
        opengl_y = WINDOW_HEIGHT - y
        line_end_x, line_end_y = float(x), float(opengl_y)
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
    glutCreateWindow(b"Line Clipping (Cohen-Sutherland)")
    setup_projection()
    glutDisplayFunc(display)
    glutMouseFunc(mouse_click)
    glutMotionFunc(mouse_drag)
    glutMainLoop()

if __name__ == "__main__":
    main()
