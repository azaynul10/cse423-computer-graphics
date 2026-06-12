# 📹 Recording and Adding Visual GIFs

To populate the homepage hero montage and the final project walkthrough, you can record animations of the local Python apps and the browser visualizers. Here is the recommended workflow to generate optimized, small-size GIFs:

---

## 🛠️ Recommended Tools
1. **ScreenToGif (Windows - Free & Open Source):**
   - The absolute best tool for recording selected screen regions directly into highly optimized GIF format.
   - [Download ScreenToGif](https://www.screentogif.com/)
2. **FFmpeg (Command Line - Multiplatform):**
   - Ideal for converting recorded `.mp4` video captures into `.gif` files.
   - Command to convert a video to an optimized GIF:
     ```bash
     ffmpeg -i input.mp4 -vf "fps=15,scale=480:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" -loop 0 output.gif
     ```

---

## 📂 Visual Asset Mappings

Please save your captured GIF animations in this directory with these exact file names so they automatically load in the markdown README layouts:

1. **`docs/assets/montage.gif`** (Main README Hero):
   - **What to record:** Open the `docs/index.html` hub, click through a few demos (like line-drawing and Phong shading), move the sliders, and capture a 15-20 second loop.
2. **`docs/assets/gameplay.gif`** (Final Project README):
   - **What to record:** Launch the final project game (`python final-project/cpu_core_defense.py`), play for 20-30 seconds (spawning firewalls and shooting viruses), and record the window.
