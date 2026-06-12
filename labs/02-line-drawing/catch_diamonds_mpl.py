# Educational reference only. Do not submit as your own. See ACADEMIC_INTEGRITY.md.
# ==============================================================================
# CSE423: Computer Graphics (BRAC University)
# Lab 02 - Midpoint Line Algorithm (MPL) Game: Catch the Diamonds!
# ==============================================================================
# Features:
#   - Fall-down diamond dodging game. Catch falling gems using a slider.
#   - Draws all boundaries, diamonds, sliders, and controls using custom line-
#     drawing code (draw_line_mpl) instead of OpenGL primitives (GL_LINES).
#   - Implements full 8-zone Midpoint Line Algorithm:
#     - Converts any line coordinates to Zone 0, computes calculations, and
#       converts coordinates back before plotting.
#   - Interaction:
#     - Left / Right Arrow keys: Slide catcher left and right.
#     - 'c' / 'C' key: Toggle cheat mode (auto-catcher catches gems).
#     - Mouse clicks: Interact with Restart (teal left arrow), Play/Pause (yellow),
#       and Exit (red cross) buttons on HUD.
# ==============================================================================

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

# Window configurations
window_width = 500
window_height = 600

# Game entities state
catcher_width = 120
catcher_height = 20
catcher_x = window_width // 2
catcher_y = 20
catcher_color = (1.0, 1.0, 1.0)

diamond_size = 15
diamond_x = random.randint(50, window_width - 50)
diamond_y = window_height - 50
diamond_speed = 2.0
diamond_color = (random.random(), random.random(), random.random())

score = 0
frame_tick = 0
is_paused = False
game_over = False
cheat_mode = False

# ==============================================================================
# MIDPOINT LINE ALGORITHM IMPLEMENTATION (8 ZONES)
# ==============================================================================

def get_zone(dx, dy):
    """Determines which of the 8 octants (0 to 7) a line segment belongs to."""
    if abs(dx) >= abs(dy):
        # X is the driver axis (Zones 0, 3, 4, 7)
        if dx > 0:
            return 0 if dy > 0 else 7
        else:
            return 3 if dy > 0 else 4
    else:
        # Y is the driver axis (Zones 1, 2, 5, 6)
        if dy > 0:
            return 1 if dx > 0 else 2
        else:
            return 6 if dx > 0 else 5

def convert_to_zone0(zone, x, y):
    """Maps coordinate (x, y) from the given zone into Zone 0."""
    convert = {
        0: (x, y),
        1: (y, x),
        2: (y, -x),
        3: (-x, y),
        4: (-x, -y),
        5: (-y, -x),
        6: (-y, x),
        7: (x, -y)
    }
    return convert[zone]

def convert_from_zone0(zone, x, y):
    """Maps coordinate (x, y) from Zone 0 back to its original zone."""
    reverts = {
        0: (x, y),
        1: (y, x),
        2: (-y, x),
        3: (-x, y),
        4: (-x, -y),
        5: (-y, -x),
        6: (y, -x),
        7: (x, -y)
    }
    return reverts[zone]

def draw_line_mpl(x1, y1, x2, y2):
    """Draws a line between (x1, y1) and (x2, y2) using the Midpoint Line Algorithm."""
    dx = x2 - x1
    dy = y2 - y1
    zone = get_zone(dx, dy)
    
    # Map coordinates to Zone 0 reference
    x1_0, y1_0 = convert_to_zone0(zone, x1, y1)
    x2_0, y2_0 = convert_to_zone0(zone, x2, y2)
    
    # Recalculate dx and dy for Zone 0
    dx_0 = x2_0 - x1_0
    dy_0 = y2_0 - y1_0
    
    # Calculate decision parameter step values
    d = 2 * dy_0 - dx_0
    incE = 2 * dy_0
    incNE = 2 * (dy_0 - dx_0)
    
    x, y = x1_0, y1_0
    glBegin(GL_POINTS)
    while x <= x2_0:
        # Convert back from Zone 0 to draw coordinate
        plot_x, plot_y = convert_from_zone0(zone, x, y)
        glVertex2f(plot_x, plot_y)
        
        if d > 0:
            d += incNE
            y += 1
        else:
            d += incE
        x += 1
    glEnd()

# ==============================================================================
# HUD & GAME OBJECTS RENDERING
# ==============================================================================

def draw_catcher():
    glColor3f(*catcher_color)
    # Bottom horizontal line
    draw_line_mpl(catcher_x - catcher_width // 2 + 10, catcher_y, catcher_x + catcher_width // 2 - 10, catcher_y)
    # Top horizontal line
    draw_line_mpl(catcher_x - catcher_width // 2, catcher_y + catcher_height, catcher_x + catcher_width // 2, catcher_y + catcher_height)
    # Left skewed vertical line
    draw_line_mpl(catcher_x - catcher_width // 2, catcher_y + catcher_height, catcher_x - catcher_width // 2 + 10, catcher_y)
    # Right skewed vertical line
    draw_line_mpl(catcher_x + catcher_width // 2, catcher_y + catcher_height, catcher_x + catcher_width // 2 - 10, catcher_y)

def draw_diamond():
    glColor3f(*diamond_color)
    top = (diamond_x, diamond_y + diamond_size)
    bottom = (diamond_x, diamond_y - diamond_size)
    left = (diamond_x - diamond_size, diamond_y)
    right = (diamond_x + diamond_size, diamond_y)
    
    # Draw four boundary lines of diamond structure
    draw_line_mpl(top[0], top[1], right[0], right[1])
    draw_line_mpl(right[0], right[1], bottom[0], bottom[1])
    draw_line_mpl(bottom[0], bottom[1], left[0], left[1])
    draw_line_mpl(left[0], left[1], top[0], top[1])

def draw_buttons():
    # Restart Button (Teal Leftwards Arrow)
    glColor3f(0.0, 0.8, 0.8)
    draw_line_mpl(20, 560, 60, 560)
    draw_line_mpl(20, 560, 40, 580)
    draw_line_mpl(20, 560, 40, 540)
    
    # Play / Pause Button (Amber/Yellow)
    glColor3f(1.0, 0.75, 0.0)
    if is_paused:
        # Play Arrow
        draw_line_mpl(241, 579, 241, 541)
        draw_line_mpl(241, 579, 269, 561)
        draw_line_mpl(241, 541, 269, 561)
    else:
        # Pause bars
        draw_line_mpl(245, 540, 245, 580)
        draw_line_mpl(265, 540, 265, 580)
        
    # Quit Button (Red Cross)
    glColor3f(1.0, 0.0, 0.0)
    draw_line_mpl(440, 580, 480, 540)
    draw_line_mpl(440, 540, 480, 580)

# ==============================================================================
# COLLISION & PHYSICS STATE MACHINE
# ==============================================================================

def check_collision():
    d_left = diamond_x - diamond_size
    d_right = diamond_x + diamond_size
    d_bottom = diamond_y - diamond_size
    d_top = diamond_y + diamond_size
    
    c_left = catcher_x - catcher_width // 2
    c_right = catcher_x + catcher_width // 2
    c_bottom = catcher_y
    c_top = catcher_y + catcher_height
    
    # AABB overlaps checks
    if d_left < c_right and d_right > c_left and d_bottom < c_top and d_top > c_bottom:
        return True
    return False

def reset_diamond():
    global diamond_x, diamond_y, diamond_color, diamond_speed
    diamond_y = window_height - 50
    diamond_x = random.randint(50, window_width - 50)
    diamond_color = (random.uniform(0.5, 1.0), random.uniform(0.5, 1.0), random.uniform(0.5, 1.0))
    diamond_speed += 0.5

def restart_game():
    global score, game_over, catcher_color, is_paused, diamond_speed
    print("Starting over!")
    score = 0
    diamond_speed = 2.0
    game_over = False
    is_paused = False
    catcher_color = (1.0, 1.0, 1.0)
    reset_diamond()

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    draw_buttons()
    draw_catcher()
    if not game_over:
        draw_diamond()
    glutSwapBuffers()

def animate():
    time.sleep(0.01)
    global diamond_y, score, game_over, catcher_color, catcher_x, frame_tick
    if not is_paused and not game_over:
        frame_tick += 1
        if frame_tick % 2 == 0:
            diamond_y -= (diamond_speed * 1.5)
        # Cheat auto-catch implementation
        if cheat_mode:
            catcher_x = diamond_x
            catcher_x = max(catcher_width // 2, min(window_width - catcher_width // 2, catcher_x))
            
        if check_collision():
            score += 1
            print(f"Score: {score}")
            reset_diamond()
        if diamond_y < 0:
            game_over = True
            catcher_color = (1.0, 0.0, 0.0)  # Catcher goes red on game over
            print(f"Game Over! Final Score: {score}")
    glutPostRedisplay()

# ==============================================================================
# CONTROLLERS & KEYBOARD HANDLERS
# ==============================================================================

def special_keys(key, x, y):
    global catcher_x
    if not is_paused and not game_over and not cheat_mode:
        if key == GLUT_KEY_LEFT:
            catcher_x = max(catcher_width // 2, catcher_x - 15)
        elif key == GLUT_KEY_RIGHT:
            catcher_x = min(window_width - catcher_width // 2, catcher_x + 15)

def keyboard(key, x, y):
    global cheat_mode
    # Press 'C' to toggle automated play
    if key == b'c' or key == b"C":
        cheat_mode = not cheat_mode
        state = "ON" if cheat_mode else "OFF"
        print(f"Cheat mode {state}")

def mouse(button, state, x, y):
    global is_paused
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        opengl_y = window_height - y
        # Check restart button click region
        if 10 <= x <= 70 and 530 <= opengl_y <= 590:
            restart_game()
        # Check play/pause button region
        elif 230 <= x <= 280 and 530 <= opengl_y <= 590:
            if not game_over:
                is_paused = not is_paused
        # Check exit button region
        elif 430 <= x <= 490 and 530 <= opengl_y <= 590:
            print(f"Goodbye! Final Score: {score}")
            glutLeaveMainLoop()

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glViewport(0, 0, window_width, window_height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, window_width, 0, window_height)
    glMatrixMode(GL_MODELVIEW)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(window_width, window_height)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Midpoint Line Algorithm: Catch the Diamonds!")
    init()
    glutDisplayFunc(display)
    glutIdleFunc(animate)
    glutSpecialFunc(special_keys)
    glutKeyboardFunc(keyboard)
    glutMouseFunc(mouse)
    glutMainLoop()

if __name__ == "__main__":
    main()
