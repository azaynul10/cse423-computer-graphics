# Educational reference only. Do not submit as your own. See ACADEMIC_INTEGRITY.md.
# ==============================================================================
# CSE423: Computer Graphics (BRAC University)
# Final Project: Cyber-Infection - CPU Core Defense
# ==============================================================================
# Features:
#   - A complete 3D graphics action game using PyOpenGL.
#   - Protect the central CPU core from incoming viruses spawning from boundary nodes.
#   - Renders customized models of player (Steve) and viruses (Zombies).
#   - Build defensive firewall blocks dynamically around your position.
#   - Weapon modes: Rapid-fire (default) and Shotgun (spread bullet trajectory).
#   - Input Key Mappings:
#     - 'w' / 's' / 'a' / 'd': Move player relative to camera heading.
#     - Spacebar: Fire weapon.
#     - 'q' / 'Q': Toggle weapon mode (Rapid-fire vs. Shotgun).
#     - 'e' / 'E': Deploy firewall block in front of player (uses grid coordinates).
#     - 'r' / 'R': Restart game upon system override (game over).
#     - Arrow keys (UP/DOWN/LEFT/RIGHT): Rotate player camera direction (Yaw & Pitch).
# ==============================================================================

import math
import random
import time

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# Window Configuration
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 800
FOV_Y = 60

CAMERA_DISTANCE = 120.0
CAMERA_Z_OFFSET = 40.0

GRID_SIZE = 40
ARENA_HALF = 600
OUT_OF_BOUNDS_LIMIT = 2000

# Player stats
PLAYER_SPEED = 15.0
TURN_SPEED = 5.0
PLAYER_RADIUS = 15.0
PLAYER_START_POS = [0.0, -400.0, 20.0]

# Central CPU core stats
MAX_CORE_HEALTH = 500.0
CORE_RADIUS = 35
CORE_COLLISION_RADIUS = 40

# Firewall structures stats
MAX_FIREWALL_HEALTH = 100.0
FIREWALL_PROJECT_DISTANCE = 50.0
FIREWALL_SAFE_DISTANCE = 60

# Virus enemy stats
VIRUS_SPEED = 30.0
VIRUS_RADIUS = 12.0
VIRUS_DAMAGE = 100.0
VIRUS_KNOCKBACK_DAMAGE = 20.0
VIRUS_SPAWN_Z = 10.0

# Projectile stats
BULLET_SPEED = 400.0
BULLET_SIZE = 4
RAPID_FIRE_COOLDOWN = 0.15
SHOTGUN_COOLDOWN = 0.6

# Spawning variables
SPAWNER_SHIFT_INTERVAL = 10.0
SPAWNER_SAFE_DISTANCE = 100
SPAWNER_DEFAULT_POS = 400
SPAWN_BASE_DELAY = 2.0
SPAWN_MIN_DELAY = 0.5
SPAWN_WAVE_REDUCTION = 0.1

# Physics timestep configuration
MAX_DELTA_TIME = 0.05

# ==============================================================================
# MODEL RENDERERS
# ==============================================================================

def draw_cuboid(r, g, b, damage_tint=0.0):
    """Renders a wireframed solid cube with custom colors and damage indicators."""
    current_r = min(1.0, r + damage_tint)
    current_g = max(0.0, g - damage_tint)
    current_b = max(0.0, b - damage_tint)
    
    glColor3f(current_r, current_g, current_b)
    glutSolidCube(1.0)
    glColor3f(0.0, 0.0, 0.0)
    glutWireCube(1.01)

def draw_player_model():
    """Renders the player character model (Steve structure)."""
    # Torso (teal block)
    glPushMatrix()
    glTranslatef(0, 0, 10)
    glScalef(8, 4, 12)
    draw_cuboid(0.0, 1.0, 1.0)
    glPopMatrix()
    
    # Head (skin-toned block)
    glPushMatrix()
    glTranslatef(0, 0, 20)
    glScalef(8, 8, 8)
    draw_cuboid(1.0, 0.8, 0.6)
    glPopMatrix()
    
    # Left leg
    glPushMatrix()
    glTranslatef(-2, 0, 0)
    glScalef(4, 4, 12)
    draw_cuboid(0.0, 0.0, 0.8)
    glPopMatrix()
    
    # Right leg
    glPushMatrix()
    glTranslatef(2, 0, 0)
    glScalef(4, 4, 12)
    draw_cuboid(0.0, 0.0, 0.8)
    glPopMatrix()
    
    # Left arm
    glPushMatrix()
    glTranslatef(-6, 0, 10)
    glScalef(4, 4, 12)
    draw_cuboid(1.0, 0.8, 0.6)
    glPopMatrix()
    
    # Right arm
    glPushMatrix()
    glTranslatef(6, 0, 10)
    glScalef(4, 4, 12)
    draw_cuboid(1.0, 0.8, 0.6)
    glPopMatrix()
    
    # Weapon barrel
    glPushMatrix()
    glTranslatef(6, 8, 10)
    glScalef(2, 10, 2)
    draw_cuboid(1.0, 0.0, 0.0)
    glPopMatrix()

def draw_virus_model(anim_offset=0.0):
    """Renders the virus enemy model (Zombie structure with swing animations)."""
    swing = math.sin(anim_offset) * 20.0 

    # Torso (decayed teal)
    glPushMatrix()
    glTranslatef(0, 0, 10)
    glScalef(8, 4, 12)
    draw_cuboid(0.0, 0.6, 0.6)
    glPopMatrix()
    
    # Head (green block)
    glPushMatrix()
    glTranslatef(0, 0, 20)
    glScalef(8, 8, 8)
    draw_cuboid(0.2, 0.8, 0.2)
    glPopMatrix()
    
    # Left leg swing
    glPushMatrix()
    glTranslatef(-2, 0, 0)
    glRotatef(swing, 1, 0, 0)
    glTranslatef(0, 0, -6)
    glScalef(4, 4, 12)
    draw_cuboid(0.4, 0.0, 0.8)
    glPopMatrix()
    
    # Right leg swing
    glPushMatrix()
    glTranslatef(2, 0, 0)
    glRotatef(-swing, 1, 0, 0)
    glTranslatef(0, 0, -6)
    glScalef(4, 4, 12)
    draw_cuboid(0.4, 0.0, 0.8)
    glPopMatrix()
    
    # Left arm outstretched
    glPushMatrix()
    glTranslatef(-6, 0, 10)
    glRotatef(-90, 1, 0, 0)
    glTranslatef(0, 0, -6)
    glScalef(4, 4, 12)
    draw_cuboid(0.2, 0.8, 0.2)
    glPopMatrix()
    
    # Right arm outstretched
    glPushMatrix()
    glTranslatef(6, 0, 10)
    glRotatef(-90, 1, 0, 0)
    glTranslatef(0, 0, -6)
    glScalef(4, 4, 12)
    draw_cuboid(0.2, 0.8, 0.2)
    glPopMatrix()

# ==============================================================================
# GAME STATE PERSISTENCE
# ==============================================================================

class GameSession:
    def __init__(self):
        self.quadric = None
        self.last_frame_time = None
        self.reset()
        
    def reset(self):
        self.game_over = False
        self.player_pos = list(PLAYER_START_POS)
        self.player_yaw = 90.0
        self.player_pitch = 0.0
        
        self.weapon_mode = 0  # 0 = Rapid-Fire, 1 = Shotgun
        self.last_shot_time = 0.0
        
        # Entity collections
        self.bullets = []
        self.viruses = []
        self.firewalls = []
        
        # Stats & waves
        self.core_health = MAX_CORE_HEALTH
        self.wave_number = 1
        self.last_spawn_time = 0.0
        self.spawner_shift_timer = 0.0
        self.score = 0
        
        # Active spawner points
        self.spawners = [
            {"x": -500, "y": 500},
            {"x": 500, "y": 500},
            {"x": 0, "y": -550}
        ]

g_env = GameSession()

# ==============================================================================
# MATHEMATICAL HELPER UTILITIES
# ==============================================================================

def normalize_angle(angle):
    while angle <= -180:
        angle += 360
    while angle > 180:
        angle -= 360
    return angle

def get_look_vector(yaw, pitch):
    yaw_rad = math.radians(yaw)
    pitch_rad = math.radians(pitch)
    look_dir_x = math.cos(yaw_rad) * math.cos(pitch_rad)
    look_dir_y = math.sin(yaw_rad) * math.cos(pitch_rad)
    look_dir_z = math.sin(pitch_rad)
    return look_dir_x, look_dir_y, look_dir_z

def distance_3d(x1, y1, z1, x2, y2, z2):
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2)

def draw_hud_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    """Draws 2D status details on the window viewport screen overlay."""
    glColor3f(1.0, 1.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, WINDOW_WIDTH, 0, WINDOW_HEIGHT)
    
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    glRasterPos2f(x, y)
    for character in text:
        glutBitmapCharacter(font, ord(character))
        
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

# ==============================================================================
# SHOOTING & DEPLOYMENT SYSTEMS
# ==============================================================================

def fire_weapon():
    current_time = time.time()
    
    if g_env.weapon_mode == 0:
        # Rapid-Fire cooldown logic
        if current_time - g_env.last_shot_time < RAPID_FIRE_COOLDOWN:
            return
            
        lx = math.cos(math.radians(g_env.player_yaw))
        ly = math.sin(math.radians(g_env.player_yaw))
        
        spawn_x = g_env.player_pos[0] + (lx * 10.0) 
        spawn_y = g_env.player_pos[1] + (ly * 10.0)
        spawn_z = g_env.player_pos[2] + 5.0 
        
        g_env.bullets.append({
            "x": spawn_x, "y": spawn_y, "z": spawn_z,
            "dx": lx, "dy": ly, "dz": 0.0, 
            "is_dead": False
        })
        g_env.last_shot_time = current_time
        
    elif g_env.weapon_mode == 1:
        # Shotgun triple-angle spread logic
        if current_time - g_env.last_shot_time < SHOTGUN_COOLDOWN:
            return
            
        for angle_offset in [-10, 0, 10]:
            spread_yaw = g_env.player_yaw + angle_offset
            lx = math.cos(math.radians(spread_yaw))
            ly = math.sin(math.radians(spread_yaw))
            
            spawn_x = g_env.player_pos[0] + (lx * 10.0)
            spawn_y = g_env.player_pos[1] + (ly * 10.0)
            spawn_z = g_env.player_pos[2] + 5.0
            
            g_env.bullets.append({
                "x": spawn_x, "y": spawn_y, "z": spawn_z,
                "dx": lx, "dy": ly, "dz": 0.0, 
                "is_dead": False
            })
            
        g_env.last_shot_time = current_time

def place_firewall():
    """Projects a firewall block in front of the player on the local grid."""
    spawn_x = g_env.player_pos[0] + math.cos(math.radians(g_env.player_yaw)) * FIREWALL_PROJECT_DISTANCE
    spawn_y = g_env.player_pos[1] + math.sin(math.radians(g_env.player_yaw)) * FIREWALL_PROJECT_DISTANCE
    
    # Snap to grid
    firewall_x = round(spawn_x / GRID_SIZE) * GRID_SIZE
    firewall_y = round(spawn_y / GRID_SIZE) * GRID_SIZE
    
    # Prevent placing wall on core boundary
    if distance_3d(firewall_x, firewall_y, 0, 0, 0, 0) < FIREWALL_SAFE_DISTANCE:
        return
    # Arena boundary check
    if abs(firewall_x) > ARENA_HALF or abs(firewall_y) > ARENA_HALF:
        return
    # Check if wall already exists
    for firewall in g_env.firewalls:
        if firewall["x"] == firewall_x and firewall["y"] == firewall_y:
            return
            
    g_env.firewalls.append({
        "x": firewall_x,
        "y": firewall_y,
        "hp": MAX_FIREWALL_HEALTH
    })

# ==============================================================================
# KEYBOARD & PHYSICS ENGINE LOOPS
# ==============================================================================

def keyboard_listener(key, x, y):
    key = key.lower()
    if g_env.game_over:
        if key == b'r':
            g_env.reset()
        return
    
    look_dir_x, look_dir_y, _ = get_look_vector(g_env.player_yaw, 0)
    right_dir_x, right_dir_y = look_dir_y, -look_dir_x
    
    if key == b'w':
        g_env.player_pos[0] += look_dir_x * PLAYER_SPEED
        g_env.player_pos[1] += look_dir_y * PLAYER_SPEED
    elif key == b's':
        g_env.player_pos[0] -= look_dir_x * PLAYER_SPEED
        g_env.player_pos[1] -= look_dir_y * PLAYER_SPEED
    elif key == b'a':
        g_env.player_pos[0] -= right_dir_x * PLAYER_SPEED
        g_env.player_pos[1] -= right_dir_y * PLAYER_SPEED
    elif key == b'd':
        g_env.player_pos[0] += right_dir_x * PLAYER_SPEED
        g_env.player_pos[1] += right_dir_y * PLAYER_SPEED
    elif key == b' ':
        fire_weapon()
    elif key == b'q':
        g_env.weapon_mode = 1 - g_env.weapon_mode
    elif key == b'e':
        place_firewall()

def special_key_listener(key, x, y):
    if g_env.game_over:
        return
    if key == GLUT_KEY_LEFT:
        g_env.player_yaw = normalize_angle(g_env.player_yaw + TURN_SPEED)
    elif key == GLUT_KEY_RIGHT:
        g_env.player_yaw = normalize_angle(g_env.player_yaw - TURN_SPEED)
    elif key == GLUT_KEY_UP:
        g_env.player_pitch = max(-89.0, min(89.0, g_env.player_pitch + TURN_SPEED))
    elif key == GLUT_KEY_DOWN:
        g_env.player_pitch = max(-89.0, min(89.0, g_env.player_pitch - TURN_SPEED))

def manage_enemy_spawns(dt, current_time):
    g_env.spawner_shift_timer += dt
    # Shift spawning nodes coordinates periodically
    if g_env.spawner_shift_timer > SPAWNER_SHIFT_INTERVAL:
        g_env.spawner_shift_timer = 0
        for spawner in g_env.spawners:
            spawner["x"] = random.uniform(-ARENA_HALF + 50, ARENA_HALF - 50)
            spawner["y"] = random.uniform(-ARENA_HALF + 50, ARENA_HALF - 50)
            
            if abs(spawner["x"]) < SPAWNER_SAFE_DISTANCE and abs(spawner["y"]) < SPAWNER_SAFE_DISTANCE:
                spawner["x"] = SPAWNER_DEFAULT_POS
                spawner["y"] = SPAWNER_DEFAULT_POS

    spawn_delay = max(SPAWN_MIN_DELAY, SPAWN_BASE_DELAY - (g_env.wave_number * SPAWN_WAVE_REDUCTION))
    if current_time - g_env.last_spawn_time > spawn_delay:
        spawner = random.choice(g_env.spawners)
        g_env.viruses.append({
            "x": spawner["x"], "y": spawner["y"], "z": VIRUS_SPAWN_Z,
            "is_dead": False
        })
        g_env.last_spawn_time = current_time

def move_bullets(dt):
    for i in range(len(g_env.bullets)):
        b = g_env.bullets[i]
        if b.get("is_dead"): 
            continue
        b["x"] += b["dx"] * BULLET_SPEED * dt
        b["y"] += b["dy"] * BULLET_SPEED * dt
        b["z"] += b["dz"] * BULLET_SPEED * dt
        
        # Out of bounds boundary check
        if abs(b["x"]) > OUT_OF_BOUNDS_LIMIT or abs(b["y"]) > OUT_OF_BOUNDS_LIMIT:
            b["is_dead"] = True

def move_zombies_and_hit_stuff(dt):
    i = 0
    while i < len(g_env.viruses):
        v = g_env.viruses[i]
        i += 1
        if v.get("is_dead"): 
            continue
        
        # Chase logic towards core (origin 0,0,0)
        dist_to_core = math.sqrt(v["x"]**2 + v["y"]**2)
        dir_x = -(v["x"] / dist_to_core) if dist_to_core > 0 else 0
        dir_y = -(v["y"] / dist_to_core) if dist_to_core > 0 else 0
        
        v["x"] += dir_x * VIRUS_SPEED * dt
        v["y"] += dir_y * VIRUS_SPEED * dt
        
        # Clip viruses to arena walls
        max_limit = ARENA_HALF - VIRUS_RADIUS
        v["x"] = max(-max_limit, min(max_limit, v["x"]))
        v["y"] = max(-max_limit, min(max_limit, v["y"]))

        # Collision check against player firewalls
        for fw in g_env.firewalls:
            if fw.get("is_dead"): 
                continue
            dist_sq = (v["x"] - fw["x"])**2 + (v["y"] - fw["y"])**2
            min_dist = (GRID_SIZE/2 + VIRUS_RADIUS)
            
            if dist_sq < min_dist**2:
                # Damage firewall
                fw["hp"] -= VIRUS_DAMAGE * dt
                if fw["hp"] <= 0:
                    fw["is_dead"] = True
                
                # Deflect virus coordinate
                v["x"] -= dir_x * VIRUS_SPEED * dt
                v["y"] -= dir_y * VIRUS_SPEED * dt
                v["x"] += dir_y * VIRUS_SPEED * dt * 1.5 
                v["y"] -= dir_x * VIRUS_SPEED * dt * 1.5

        # Collision check against CPU central core
        if dist_to_core < (CORE_COLLISION_RADIUS + VIRUS_RADIUS):
            g_env.core_health -= VIRUS_DAMAGE
            v["is_dead"] = True
            if g_env.core_health <= 0:
                g_env.game_over = True
            continue 

        # Collision check against player projectiles
        for b in g_env.bullets:
            if b.get("is_dead"): 
                continue
            dx = v["x"] - b["x"]
            dy = v["y"] - b["y"]
            dist_sq_bullet = (dx * dx) + (dy * dy)
            min_dist = VIRUS_RADIUS + BULLET_SIZE
            if dist_sq_bullet < (min_dist * min_dist):
                v["is_dead"] = True
                b["is_dead"] = True
                g_env.score += 10
                break 
                
        if v.get("is_dead"): 
            continue

        # Collision check against player model (Steve)
        dist_sq_player = (v["x"] - g_env.player_pos[0])**2 + (v["y"] - g_env.player_pos[1])**2
        if dist_sq_player < (VIRUS_RADIUS + PLAYER_RADIUS)**2:
            v["is_dead"] = True
            
            # Apply knockback translation
            push_x = g_env.player_pos[0] - v["x"]
            push_y = g_env.player_pos[1] - v["y"]
            push_dist = math.sqrt(push_x**2 + push_y**2)
            
            if push_dist > 0:
                g_env.player_pos[0] += (push_x / push_dist) * 40.0
                g_env.player_pos[1] += (push_y / push_dist) * 40.0
            
            g_env.core_health -= VIRUS_KNOCKBACK_DAMAGE
            if g_env.core_health <= 0:
                g_env.game_over = True

def remove_destroyed_stuff():
    g_env.bullets = [b for b in g_env.bullets if not b.get("is_dead")]
    g_env.viruses = [v for v in g_env.viruses if not v.get("is_dead")]
    g_env.firewalls = [fw for fw in g_env.firewalls if not fw.get("is_dead")]

def update_game(dt):
    if g_env.game_over:
        return
    current_time = time.time()
    
    manage_enemy_spawns(dt, current_time)
    move_bullets(dt)
    move_zombies_and_hit_stuff(dt)
    remove_destroyed_stuff()

def idle():
    current_time = time.time()
    if g_env.last_frame_time is None:
        g_env.last_frame_time = current_time
        
    dt = min(current_time - g_env.last_frame_time, MAX_DELTA_TIME)
    g_env.last_frame_time = current_time
    
    update_game(dt)
    glutPostRedisplay()

# ==============================================================================
# SCENE RENDER LOOPS
# ==============================================================================

def _setup_camera():
    look_dir_x, look_dir_y, look_dir_z = get_look_vector(g_env.player_yaw, g_env.player_pitch)
    if g_env.game_over:
        cam_x = g_env.player_pos[0] - (look_dir_x * CAMERA_DISTANCE * 2.0)
        cam_y = g_env.player_pos[1] - (look_dir_y * CAMERA_DISTANCE * 2.0)
        cam_z = g_env.player_pos[2] + CAMERA_Z_OFFSET * 2.5
    else:
        cam_x = g_env.player_pos[0] - (look_dir_x * CAMERA_DISTANCE)
        cam_y = g_env.player_pos[1] - (look_dir_y * CAMERA_DISTANCE)
        cam_z = g_env.player_pos[2] + CAMERA_Z_OFFSET
        
    gluLookAt(
        cam_x, cam_y, cam_z,
        g_env.player_pos[0], g_env.player_pos[1], g_env.player_pos[2],
        0, 0, 1
    )

def _draw_motherboard():
    """Draws grid lines representing the motherboard layout board."""
    glDisable(GL_LIGHTING) 
    glBegin(GL_LINES)
    glColor3f(0.0, 0.4, 0.2)
    for i in range(-ARENA_HALF, ARENA_HALF + GRID_SIZE, GRID_SIZE):
        glVertex3f(i, -ARENA_HALF, 0)
        glVertex3f(i, ARENA_HALF, 0)
        glVertex3f(-ARENA_HALF, i, 0)
        glVertex3f(ARENA_HALF, i, 0)
    glEnd()
    glEnable(GL_LIGHTING)

def _draw_core():
    """Renders central CPU core sphere. Colors shift red based on integrity loss."""
    health_ratio = max(0.0, g_env.core_health / MAX_CORE_HEALTH)
    red_color = 1.0 - health_ratio
    blue_color = health_ratio
    
    glPushMatrix()
    glTranslatef(0, 0, 30)
    glColor3f(red_color, 0.0, blue_color)
    gluSphere(g_env.quadric, CORE_RADIUS, 32, 32)
    glPopMatrix()

def _draw_spawners():
    """Draws colored outer spawner nodes with sizing pulses."""
    positions = [(0, ARENA_HALF - 20), (0, -ARENA_HALF + 20), (ARENA_HALF - 20, 0), (-ARENA_HALF + 20, 0)]
    glColor3f(1.0, 0.0, 0.0)
    for px, py in positions:
        glPushMatrix()
        glTranslatef(px, py, 15)
        scale = 1.0 + 0.2 * math.sin(time.time() * 5.0)
        glScalef(scale, scale, scale)
        glutSolidSphere(20, 16, 16)
        glPopMatrix()

def _draw_firewalls():
    """Draws firewall cubes. Vertical height scales down with damage."""
    for fw in g_env.firewalls:
        if fw.get("is_dead"): 
            continue
        glPushMatrix()
        wall_height = GRID_SIZE
        glTranslatef(fw["x"], fw["y"], wall_height / 2)
        hp_ratio = fw["hp"] / MAX_FIREWALL_HEALTH
        glScalef(1.0, 1.0, hp_ratio * 2.5) 
        glColor3f(1.0, 0.5, 0.0)
        glutSolidCube(GRID_SIZE)
        glPopMatrix()

def _draw_player():
    glPushMatrix()
    glTranslatef(g_env.player_pos[0], g_env.player_pos[1], g_env.player_pos[2])
    if g_env.game_over:
        glTranslatef(0, 0, -10)
        glRotatef(-90, 1, 0, 0)
    else:
        glRotatef(g_env.player_yaw - 90, 0, 0, 1)
    draw_player_model() 
    glPopMatrix()

def _draw_viruses():
    for v in g_env.viruses:
        if v.get("is_dead"): 
            continue
        glPushMatrix()
        glTranslatef(v["x"], v["y"], VIRUS_SPAWN_Z) 
        
        # Face core
        angle = math.degrees(math.atan2(-v["y"], -v["x"])) + 90
        glRotatef(angle, 0, 0, 1)
        
        if g_env.game_over:
            draw_virus_model(anim_offset=0.0)
        else:
            draw_virus_model(anim_offset=(v["x"] + v["y"]) * 0.1) 
        glPopMatrix()

def _draw_bullets():
    for bullet in g_env.bullets:
        if bullet.get("is_dead"):
            continue
        glPushMatrix()
        glTranslatef(bullet["x"], bullet["y"], bullet["z"])
        glColor3f(0.0, 1.0, 1.0)
        glutSolidCube(BULLET_SIZE)
        glPopMatrix()

def _draw_hud():
    glDisable(GL_LIGHTING)
    weapon_name = "Rapid-Fire" if g_env.weapon_mode == 0 else "Shotgun"
    draw_hud_text(10, 770, f"Core Integrity: {int(g_env.core_health)} / {int(MAX_CORE_HEALTH)}")
    draw_hud_text(10, 740, f"Weapon Mode: {weapon_name} (Press Q)")
    draw_hud_text(10, 710, "Press 'E' to deploy Firewall") 
    draw_hud_text(10, 680, f"System Score: {g_env.score}")
    
    if g_env.game_over:
        draw_hud_text(400, 430, "SYSTEM OVERRIDDEN - CORE DESTROYED")
        draw_hud_text(400, 400, f"Final Score: {g_env.score}")
        draw_hud_text(400, 370, "Press 'R' to Reboot System")
    glEnable(GL_LIGHTING)

def _draw_boundary_walls():
    wall_height = 100.0
    wall_thickness = 10.0
    wall_length = (ARENA_HALF * 2) + wall_thickness 
    glColor3f(0.0, 0.3, 0.5) 
    
    # North
    glPushMatrix()
    glTranslatef(0, ARENA_HALF, wall_height / 2)
    glScalef(wall_length, wall_thickness, wall_height)
    glutSolidCube(1.0)
    glPopMatrix()
    # South
    glPushMatrix()
    glTranslatef(0, -ARENA_HALF, wall_height / 2)
    glScalef(wall_length, wall_thickness, wall_height)
    glutSolidCube(1.0)
    glPopMatrix()
    # East
    glPushMatrix()
    glTranslatef(ARENA_HALF, 0, wall_height / 2)
    glScalef(wall_thickness, wall_length, wall_height)
    glutSolidCube(1.0)
    glPopMatrix()
    # West
    glPushMatrix()
    glTranslatef(-ARENA_HALF, 0, wall_height / 2)
    glScalef(wall_thickness, wall_length, wall_height)
    glutSolidCube(1.0)
    glPopMatrix()

def draw_scene():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glViewport(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT)
    
    # Camera View frustum projection
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(FOV_Y, WINDOW_WIDTH / WINDOW_HEIGHT, 0.1, OUT_OF_BOUNDS_LIMIT)
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    _setup_camera()
    _draw_motherboard()
    _draw_boundary_walls()
    
    _draw_core()
    _draw_player()
    _draw_spawners()
    _draw_firewalls()
    _draw_viruses()
    _draw_bullets()
    
    _draw_hud()
    glutSwapBuffers()

# ==============================================================================
# MAIN SYSTEM INITIALIZER
# ==============================================================================

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutCreateWindow(b"Final Project: Cyber-Infection Core Defense")
    
    glEnable(GL_DEPTH_TEST)

    # Lighting configurations
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    
    light_ambient = [0.2, 0.2, 0.2, 1.0]
    light_diffuse = [0.8, 0.8, 0.8, 1.0]
    light_position = [0.0, 100.0, 100.0, 1.0]
    
    glLightfv(GL_LIGHT0, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT0, GL_POSITION, light_position)
    
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT, GL_AMBIENT_AND_DIFFUSE)
    
    g_env.quadric = gluNewQuadric()
    g_env.reset()
    
    glutDisplayFunc(draw_scene)
    glutIdleFunc(idle)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    
    glutMainLoop()

if __name__ == "__main__":
    main()
