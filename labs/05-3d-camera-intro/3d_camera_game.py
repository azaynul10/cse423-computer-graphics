# Educational reference only. Do not submit as your own. See ACADEMIC_INTEGRITY.md.
# ==============================================================================
# CSE423: Computer Graphics (BRAC University)
# Lab 05 - 3D camera controls and Transformations
# ==============================================================================
# Features:
#   - Interactive 3D shooter game environment.
#   - Illustrates depth testing (GL_DEPTH_TEST), perspective projections 
#     (gluPerspective), and camera translations (gluLookAt).
#   - Player can shoot yellow bullets and dodge incoming red/black spherical
#     enemies (baddies).
#   - Mappings:
#     - 'w' / 's': Move player forward / backward.
#     - 'a' / 'd': Rotate camera yaw (left/right).
#     - Spacebar: Fire projectile.
#     - 'c': Toggle auto-aim cheat mode.
#     - 'v': Toggle auto-aim tracking view.
#     - 'r': Restart match.
#     - RIGHT CLICK: Toggle between First-Person and Third-Person view.
#     - Left / Right Arrow keys: Rotate camera around scene.
# ==============================================================================

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random
import time

class GameData:
    def __init__(self):
        # Player coordinates & direction
        self.p_x = 0.0
        self.p_z = 200.0
        self.p_y = 15.0
        self.yaw_angle = 0.0
        
        # Camera attributes
        self.global_cam_angle = 0.0
        self.cam_third_person = True
        
        # Game stats
        self.hp = 5
        self.points = 0
        self.miss_count = 0
        self.is_dead = False
        
        # Cheat configuration
        self.cheat_c_active = False
        self.cheat_v_active = False
        
        # Lists for entities
        self.b_list = []  # Projectiles
        self.e_list = []  # Enemies
        
        # Frame timers
        self.prev_t = time.time()
        self.fire_cd = 0.0

st = GameData()

def spawn_baddie():
    """Spawns an enemy at a distance from the player's position."""
    spawn_dist = 0
    nx, nz = 0, 0
    while spawn_dist < 300:
        nx = random.uniform(-400, 400)
        nz = random.uniform(-400, 400)
        dist_sq = (nx - st.p_x)**2 + (nz - st.p_z)**2
        spawn_dist = math.sqrt(dist_sq)
        
    st.e_list.append({
        'x': nx, 
        'z': nz, 
        'phase': random.random() * 10.0
    })

def reboot_match():
    st.p_x = 0.0
    st.p_z = 200.0
    st.yaw_angle = 0.0
    st.global_cam_angle = 0.0
    st.hp = 5
    st.points = 0
    st.miss_count = 0
    st.is_dead = False
    st.cheat_c_active = False
    st.cheat_v_active = False
    st.cam_third_person = True
    st.b_list.clear()
    st.e_list.clear()
    for _ in range(5):
        spawn_baddie()

def get_closest_target():
    best_dist = 9999999.0
    target = None
    for en in st.e_list:
        d_sq = (en['x'] - st.p_x)**2 + (en['z'] - st.p_z)**2
        if d_sq < best_dist:
            best_dist = d_sq
            target = en
    return target

def render_ui_text(x, y, msg, font=GLUT_BITMAP_HELVETICA_18):
    """Draws 2D text onto the viewport using orthogonal projection overlay."""
    glColor3f(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 800, 0, 600)
    
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    glRasterPos2f(x, y)
    for c in msg:
        glutBitmapCharacter(font, ord(c))
        
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def draw_floor():
    """Draws a checkered 3D floor grid using GL_QUADS."""
    glBegin(GL_QUADS) 
    limit = 600
    step = 40
    
    for i in range(int(-limit/step), int(limit/step)):
        for j in range(int(-limit/step), int(limit/step)):
            # Checkerboard coloring pattern
            if (i + j) & 1:
                glColor3f(0.2, 0.1, 0.3)  
            else:
                glColor3f(0.05, 0.05, 0.08) 
            
            x0 = i * step
            z0 = j * step
            x1 = x0 + step
            z1 = z0 + step
            
            glVertex3f(x0, 0, z0)
            glVertex3f(x1, 0, z0)
            glVertex3f(x1, 0, z1)
            glVertex3f(x0, 0, z1)
    glEnd()

def draw_dude():
    """Draws the player's 3D model using solid spheres and cylinders."""
    glPushMatrix()
    glTranslatef(st.p_x, st.p_y, st.p_z)
    
    if st.is_dead:
        glTranslatef(0, -10, 0)
        glRotatef(-90, 1, 0, 0)  # Tilt player when dead
    else:
        glRotatef(-math.degrees(st.yaw_angle), 0, 1, 0)
        
    quad = gluNewQuadric()
    
    # Body cylinder
    glPushMatrix()
    glTranslatef(0, -5, 0)
    glRotatef(-90, 1, 0, 0)
    glColor3f(0.1, 0.5, 0.8)
    gluCylinder(quad, 5, 5, 15, 16, 16)
    glPopMatrix()
    
    # Head sphere
    glPushMatrix()
    glTranslatef(0, 15, 0)
    glColor3f(0.9, 0.7, 0.6)
    glutSolidSphere(5, 16, 16)
    glPopMatrix()
    
    # Left Arm
    glPushMatrix()
    glTranslatef(-6, 8, 0)
    glRotatef(-90, 0, 1, 0)
    glColor3f(0.1, 0.5, 0.8)
    gluCylinder(quad, 1.5, 1.5, 10, 16, 16)
    glPopMatrix()
    
    # Right Arm
    glPushMatrix()
    glTranslatef(6, 8, 0)
    glRotatef(90, 0, 1, 0) 
    glColor3f(0.1, 0.5, 0.8)
    gluCylinder(quad, 1.5, 1.5, 10, 16, 16)
    glPopMatrix()
    
    # Left Leg
    glPushMatrix()
    glTranslatef(-3, -5, 0)
    glRotatef(90, 1, 0, 0) 
    glColor3f(0.2, 0.2, 0.2)
    gluCylinder(quad, 2, 2, 10, 16, 16)
    glPopMatrix()
    
    # Right Leg
    glPushMatrix()
    glTranslatef(3, -5, 0)
    glRotatef(90, 1, 0, 0) 
    glColor3f(0.2, 0.2, 0.2)
    gluCylinder(quad, 2, 2, 10, 16, 16)
    glPopMatrix()
    
    # Gun barrel
    glPushMatrix()
    glTranslatef(0, 5, -3)
    glRotatef(180, 1, 0, 0)
    glColor3f(0.9, 0.9, 0.1)
    gluCylinder(quad, 1.5, 1.5, 12, 16, 16)
    glPopMatrix()
    
    gluDeleteQuadric(quad)
    glPopMatrix()

def draw_bad_guys(current_t):
    """Draws enemies as floating oscillating spheres."""
    for e in st.e_list:
        glPushMatrix()
        glTranslatef(e['x'], 15, e['z'])
        
        # Scaling oscillation animation
        fluctuate = 1.0 + 0.3 * math.sin(current_t * 3.0 + e['phase'])
        glScalef(fluctuate, fluctuate, fluctuate)
        
        # Enemy Base (Dark sphere)
        glColor3f(0.1, 0.1, 0.1)
        glutSolidSphere(12.0, 16, 16)
        
        # Enemy Head (Red orb)
        glColor3f(0.9, 0.1, 0.1)
        glTranslatef(0, 15.0, 0)
        glutSolidSphere(7.0, 16, 16)
        
        glPopMatrix()

def draw_projectiles():
    glColor3f(1.0, 1.0, 0.0)
    for b in st.b_list:
        glPushMatrix()
        glTranslatef(b['x'], 15, b['z'])
        glScalef(4, 4, 4)
        glutSolidCube(1.0)
        glPopMatrix()

def update_physics():
    now = time.time()
    dt = now - st.prev_t
    st.prev_t = now
    
    if st.is_dead:
        glutPostRedisplay()
        return
        
    if st.fire_cd > 0:
        st.fire_cd -= dt

    # Auto-aim logic
    if st.cheat_c_active:
        tgt = get_closest_target()
        if tgt:
            diff_x = tgt['x'] - st.p_x
            diff_z = tgt['z'] - st.p_z
            st.yaw_angle = math.atan2(diff_x, -diff_z)
            
            if st.fire_cd <= 0:
                st.b_list.append({
                    'x': st.p_x, 
                    'z': st.p_z, 
                    'dx': math.sin(st.yaw_angle), 
                    'dz': -math.cos(st.yaw_angle),
                    'is_cheat': True
                })
                st.fire_cd = 0.4 

    # Projectile movement updates
    b_speed = 1000.0 * dt 
    b_idx = len(st.b_list) - 1
    
    while b_idx >= 0:
        b = st.b_list[b_idx]
        b['x'] += b['dx'] * b_speed
        b['z'] += b['dz'] * b_speed
        
        # Pop bullets that exceed map limits
        if abs(b['x']) > 700 or abs(b['z']) > 700:
            is_cheat_bullet = b.get('is_cheat', False)
            st.b_list.pop(b_idx)
            
            if not is_cheat_bullet:
                st.miss_count += 1
                if st.miss_count >= 10:
                    st.is_dead = True
                    print("Game Over: Missed 10 bullets!")
        b_idx -= 1

    # Enemy collision and chase logic
    e_speed = 70.0 * dt
    e_idx = len(st.e_list) - 1
    
    while e_idx >= 0:
        e = st.e_list[e_idx]
        
        # Directional chase vector towards player
        vec_x = st.p_x - e['x']
        vec_z = st.p_z - e['z']
        dist_to_p = math.sqrt(vec_x**2 + vec_z**2)
        
        if dist_to_p > 0:
            e['x'] += (vec_x / dist_to_p) * e_speed
            e['z'] += (vec_z / dist_to_p) * e_speed
            
        # Hit check against player
        if dist_to_p < 25.0:
            st.hp -= 1
            st.e_list.pop(e_idx)
            spawn_baddie()
            if st.hp <= 0:
                st.is_dead = True
                print("Game Over: Life reached zero!")
            e_idx -= 1
            continue
            
        # Collision check against player projectiles
        hit = False
        bull_idx = len(st.b_list) - 1
        while bull_idx >= 0:
            b = st.b_list[bull_idx]
            dist_b_sq = (e['x'] - b['x'])**2 + (e['z'] - b['z'])**2
            if dist_b_sq < 600.0: 
                st.b_list.pop(bull_idx)
                hit = True
                break
            bull_idx -= 1
            
        if hit:
            st.points += 10
            st.e_list.pop(e_idx)
            spawn_baddie()
            
        e_idx -= 1

    glutPostRedisplay()

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(120, 800.0/600.0, 1.0, 2000.0)
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Camera perspective updates
    if st.cam_third_person:
        cam_x = math.sin(st.global_cam_angle) * 500.0
        cam_y = 500.0
        cam_z = math.cos(st.global_cam_angle) * 500.0
        
        gluLookAt(cam_x, cam_y, cam_z, 
                  0, 0, 0, 
                  0, 1, 0)
    else:
        cam_x = st.p_x
        cam_y = st.p_y + 15
        cam_z = st.p_z
        
        tgt = get_closest_target()
        if st.cheat_v_active and st.cheat_c_active and tgt:
            look_x = tgt['x']
            look_y = 15
            look_z = tgt['z']
        else:
            look_x = st.p_x + math.sin(st.yaw_angle) * 100
            look_y = st.p_y + 15
            look_z = st.p_z - math.cos(st.yaw_angle) * 100
            
        gluLookAt(cam_x, cam_y, cam_z, 
                  look_x, look_y, look_z, 
                  0, 1, 0)

    draw_floor()
    if st.cam_third_person or st.is_dead:
        draw_dude() 
    draw_bad_guys(time.time())
    draw_projectiles()
    
    # HUD details
    ui_y = 570
    render_ui_text(10, ui_y, f"Life: {st.hp}")
    ui_y -= 25
    render_ui_text(10, ui_y, f"Score: {st.points}")
    ui_y -= 25
    render_ui_text(10, ui_y, f"Misses: {st.miss_count}/10")
    
    if st.cheat_c_active:
        ui_y -= 25
        render_ui_text(10, ui_y, "Auto-Aim ACTIVE")
    
    if st.is_dead:
        render_ui_text(350, 300, "GAME OVER")
        render_ui_text(300, 270, "Press 'R' to restart")

    glutSwapBuffers()

def keyboard(key, x, y):
    key = key.decode("utf-8").lower()
    
    if key == 'r':
        reboot_match()
        return
        
    if st.is_dead:
        return
        
    if key == 'c':
        st.cheat_c_active = not st.cheat_c_active
        if not st.cheat_c_active:
            st.cheat_v_active = False
    elif key == 'v':
        if st.cheat_c_active:
            st.cheat_v_active = not st.cheat_v_active
        
    elif key == ' ':
        # Shoot projectile
        if st.fire_cd <= 0:
            st.b_list.append({
                'x': st.p_x, 
                'z': st.p_z, 
                'dx': math.sin(st.yaw_angle), 
                'dz': -math.cos(st.yaw_angle),
                'is_cheat': False 
            })
            st.fire_cd = 0.3
            
    move_step = 10.0
    if key == 'w':
        st.p_x += math.sin(st.yaw_angle) * move_step
        st.p_z -= math.cos(st.yaw_angle) * move_step
    elif key == 's':
        st.p_x -= math.sin(st.yaw_angle) * move_step
        st.p_z += math.cos(st.yaw_angle) * move_step
    elif key == 'a':
        if not st.cheat_c_active:
            st.yaw_angle += 0.1
    elif key == 'd':
        if not st.cheat_c_active:
            st.yaw_angle -= 0.1

def special_keys(key, x, y):
    # Camera orbital rotation
    if key == GLUT_KEY_LEFT:
        st.global_cam_angle += 0.1
    elif key == GLUT_KEY_RIGHT:
        st.global_cam_angle -= 0.1
    glutPostRedisplay()

def mouse_click(button, state, x, y):
    if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        # Toggle camera view
        st.cam_third_person = not st.cam_third_person

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"3D camera game environment")
    
    glEnable(GL_DEPTH_TEST)
    glClearColor(0.0, 0.0, 0.0, 1.0)
    
    reboot_match()
    
    glutDisplayFunc(display)
    glutIdleFunc(update_physics)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special_keys)
    glutMouseFunc(mouse_click)
    
    glutMainLoop()

if __name__ == "__main__":
    main()
