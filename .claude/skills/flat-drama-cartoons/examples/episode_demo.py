"""Demo episode (about 19s) showing every set and the main poses/expressions.

python3 episode_demo.py qc       -> qc.png contact sheet
python3 episode_demo.py thumb    -> thumbnail.png
python3 episode_demo.py          -> locked_out.mp4
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from engine import *

# ---- cast (original characters)
DEV = make_char("Dev", skin=SKIN["tan"], hair=HAIR["black"], hairstyle="curly", top=COL["mustard"],
                outfit="hoodie", pants=COL["denim"], stubble=True)
NORA = make_char("Nora", skin=SKIN["light"], hair=HAIR["brown"], hairstyle="long", top=COL["red"],
                 outfit="cardigan")
MARCO = make_char("Marco", skin=SKIN["brown"], hair=HAIR["black"], hairstyle="spiky", top=COL["olive"],
                  outfit="jacket", shirt=COL["black"], stubble=True, build=1.12)


# ---- shot 1: street, Dev walks home
def s1(c, t):
    street_night(c, t)
    x = lerp(250, 820, ease(t / 3.2))
    walking = t < 3.2
    character(c, DEV, x, FLOOR, 0.95, t, "tired", "idle", look=(0.4, 0), walk=t * 7 if walking else None)
def o1(c, t): caption(c, t, 0.3, 3.8, "Dev just wanted to get home.")


# ---- shot 2: hallway, Nora in the doorway
def s2(c, t):
    hallway(c, t)
    character(c, NORA, 1350, FLOOR - 2, 0.95, t, expr_track(t, [(0, "unimpressed"), (1.2, "angry")]), "crossed",
              look=(-0.6, 0.1), talking=0.6 < t < 2.4)
    character(c, DEV, 560, 1460, 1.55, t, "shocked", pose_track(t, [(0, "idle"), (0.2, "cheeks")]),
              look=(0.7, 0), sweat=True)
def o2(c, t): bubble(c, t, 0.6, 3.6, "Who are you?", 1550, 170, (1420, 310))


# ---- shot 3: kitchen, Marco explains
def s3(c, t):
    kitchen(c, t)
    character(c, NORA, 620, FLOOR, 0.95, t, "smug", "crossed", look=(0.6, 0))
    character(c, MARCO, 1150, FLOOR, 1.0, t, "smug", pose_track(t, [(0, "hips"), (1.6, "point_out")]),
              look=(-0.5, 0), talking=0.4 < t < 3.0)
def o3(c, t): bubble(c, t, 0.4, 3.6, "Your keys don't\nwork here anymore.", 1280, 90, (1185, 300))


# ---- shot 4: close-up reaction
def s4(c, t):
    hallway(c, t, open_door=False)
    character(c, DEV, 960, 2050, 2.4, t, "shocked", "head", sweat=True)
def o4(c, t): impact(c, t, 0.15, "WHAT?!", 1500, 330, 190)


# ---- shot 5: living room, sad phone call
def s5(c, t):
    living_room(c, t)
    character(c, DEV, 980, FLOOR, 1.0, t, expr_track(t, [(0, "sad"), (2.4, "crying")]),
              pose_track(t, [(0, "phone"), (1.2, "phone_ear")]), look=(0, 0.6) if t < 1.2 else (-0.3, 0),
              prop="phone")
def o5(c, t): caption(c, t, 0.4, 3.6, "So he called the only person left...")


SHOTS = [
    Shot(4.0, s1, o1, zoom=(1.0, 1.05)),
    Shot(4.0, s2, o2, zoom=(1.0, 1.07)),
    Shot(4.0, s3, o3, zoom=(1.02, 1.08), focus=(1000, 500)),
    Shot(2.6, s4, o4, zoom=(1.0, 1.12), shake=(0.1, 0.7, 14)),
    Shot(4.4, s5, o5, zoom=(1.0, 1.08), focus=(980, 450)),
]


def thumbnail(c):
    hallway(c, 0)
    character(c, NORA, 1350, FLOOR - 2, 0.95, 0.5, "unimpressed", "crossed", look=(-0.6, 0.1), blinks=[])
    character(c, DEV, 580, 1460, 1.55, 0.5, "shocked", "cheeks", look=(0.7, 0), sweat=True, blinks=[])
    vignette(c)
    title(c, 9, [("LOCKED", WHITE), ("OUT.", RED)], x=70, y=225, size=180)


if __name__ == "__main__":
    main(SHOTS, "locked_out.mp4", thumb=thumbnail)
