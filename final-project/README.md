# Final Project: Cyber-Infection - CPU Core Defense

Welcome to the **CSE423 Final Project Showcase**! This folder houses **Cyber-Infection: CPU Core Defense**, a comprehensive 3D arcade defense game built entirely in Python using PyOpenGL.

---

> [!WARNING]  
> ### ⚖️ Academic Integrity Notice
> This project code is for **educational reference and learning purposes only**. Copying this game or submitting it as your own course project is a major violation of university guidelines. Study the camera configurations, transformation matrices, and collision loops, then design your own unique project. Refer to [ACADEMIC_INTEGRITY.md](file:///c:/Users/Abedi/Downloads/CSE423/ACADEMIC_INTEGRITY.md) for more details.

---

## 📽️ Gameplay Showcase
*(A gameplay GIF showing Steve firing shotguns and constructing firewalls against viruses on the motherboard layout will be placed here).*

![Gameplay Placeholder](file:///c:/Users/Abedi/Downloads/CSE423/docs/assets/gameplay.gif)

---

## 🎮 Game Features

1. **Checkered Motherboard Arena:** A custom 3D checkered grid representing a computer motherboard, enclosed within boundary walls.
2. **Central CPU Core:** A glowing orb situated at the origin $(0, 0, 30)$ that turns red as it absorbs damage. The system overrides (game over) when core health hits zero.
3. **Steve & Zombie Models:** Customized 3D block characters built using composite scaled cuboids (`glutSolidCube`). Zombies animate swing steps as they march towards the core.
4. **Defensive Firewalls:** Deploy wall modules on the grid in front of you. Firewall nodes absorb incoming damage, and their scale visually decays as they lose integrity.
5. **Double Weapons System:** Toggle between default linear **Rapid-Fire** shooting and wide-spread **Shotgun** bursts.

---

## ⌨️ Game Controls

| Key | Action |
| :--- | :--- |
| **`w` / `s`** | Move player forward / backward relative to camera heading |
| **`a` / `d`** | Strafe player left / right |
| **Spacebar** | Fire currently selected weapon |
| **`q` / `Q`** | Toggle weapon mode (Rapid-fire vs. Shotgun) |
| **`e` / `E`** | Deploy firewall block in front of player |
| **`r` / `R`** | Restart game upon system override (game over) |
| **LEFT / RIGHT Arrow** | Rotate player yaw (direction of movement) |
| **UP / DOWN Arrow** | Rotate player camera pitch (look up / down) |

---

## 📐 Implementation Details

### 💡 3D Lighting & Shadows
The project initializes a global ambient and diffuse lighting profile to give Steve, the Core, and the Zombies a premium 3D look:
```python
glEnable(GL_LIGHTING)
glEnable(GL_LIGHT0)
glLightfv(GL_LIGHT0, GL_AMBIENT, [0.2, 0.2, 0.2, 1.0])
glLightfv(GL_LIGHT0, GL_DIFFUSE, [0.8, 0.8, 0.8, 1.0])
glLightfv(GL_LIGHT0, GL_POSITION, [0.0, 100.0, 100.0, 1.0])
```

### 📸 Camera Look-At Vector
The camera automatically trails the player character at a fixed height and distance offset, mapping its view matrix smoothly based on player inputs:
```python
gluLookAt(
    cam_x, cam_y, cam_z,
    player_pos_x, player_pos_y, player_pos_z,
    0, 0, 1  # Z-axis is up
)
```

---

## 🚀 How to Run
1. Navigate to the root directory and ensure pinned requirements are installed:
   ```bash
   pip install -r requirements.txt
   ```
2. Launch the game file:
   ```bash
   python final-project/cpu_core_defense.py
   ```
