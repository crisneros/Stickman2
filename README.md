# Stickman2: low-poly 3D Shorts in code

Read `STYLE.md` first. Everything renders in Blender as a Python module (Python 3.13), no GPU needed.

    pip install bpy numpy soundfile scipy pillow pocketsphinx
    (cd shorts/lend20/audio && python3 align.py)  # word times
    engine/run.sh lend20 still OUT 360 6 s01 s02       # quick look at shots
    engine/run.sh lend20 anim  OUT 200 2               # motion check, about 2 minutes
    engine/run.sh lend20 anim  OUT 810 4               # final frames, about an hour on 4 cores
    python3 shorts/lend20/audio/mix.py          # voice + music + effects
    python3 engine/captions.py shorts/lend20/audio/w.json OUT OUT_CAPTIONED 24 1146 1080

- `engine/lowpoly.py`: parts, character rig, lights, camera, snap animation
- `engine/captions.py`: captions, vignette, grain, upscale to 1080x1920
- `shorts/lend20/shots.py`: cast, sets and the 29 shots

## Making a new Short
1. `shorts/NAME/audio/`: `vo.mp3`, `script.txt` (`[spoken words|CAPTION]` overrides a caption), `music.mp3`, then `python3 engine/voice.py shorts/NAME/audio 1.08`
2. `shorts/NAME/shots.py` using `engine/studio.py` (cast, horse, phone, rooms) and `shorts/NAME/audio/mix.py` using `engine/sound.py`
3. `engine/run.sh NAME anim OUT 810 4`, then `engine/finish.sh NAME OUT NAME.mp4`
