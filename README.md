# Stickman2: 2D puppets in 3D sets

Code-made cartoon stories. The style rules are in [STYLE_GUIDE.md](STYLE_GUIDE.md).

    npm install && pip install pocketsphinx soundfile scipy numpy      # also needs ffmpeg (with rubberband) and Playwright + Chromium
    python3 engine/align.py audio/voice_raw.mp3 audio/script.txt audio/voice.wav audio/voice.json 0.2 1.0   # pauses, word times, mouth
    node engine/render.mjs bank-balance sheet            # one still per shot, in out/st
    node engine/render.mjs bank-balance sheet 12.5 30    # stills at given seconds
    node engine/render.mjs bank-balance video 4          # out/picture.mp4 (about 7 min on 4 cores)
    python3 episodes/bank-balance/mix.py                 # out/mix.wav (-16 LUFS)
    ffmpeg -i out/picture.mp4 -i out/mix.wav -c:v copy -c:a aac -b:a 256k -shortest out/final.mp4

The full 5:39 episode is `episodes/full` (about 35 min to render on 4 cores):

    python3 episodes/full/assemble.py                    # 4 narration parts -> voice.wav, voice.json, captions.srt
    node engine/render.mjs full video 4
    python3 episodes/full/mix.py                         # out/mix_full.wav, music looped by mood
    ffmpeg -i out/picture.mp4 -i out/mix_full.wav -c:v copy -c:a aac -b:a 256k -shortest out/full.mp4

| File | What it holds |
|---|---|
| `engine/puppet.js` | The rig and the cast (`LOOKS`): faces, hands, hair, outfits |
| `engine/set_cafe.js` | The 3D café. Copy it to make a new set |
| `engine/sets_city.js` | The street, the bank and the vault |
| `engine/sfx.py` | Synthesised sound effects |
| `engine/stage.js` | Camera, shadows, lip sync, blur, money labels, explainer page |
| `episodes/*/shots.js` | The shot list. Every cut is tied to a spoken phrase, so a new voice take re-times itself |

Pose controls: `yaw pitch tilt lean bob`, eyes `lid lx ly wide blink`, `brow` (+angry, -sad) `browUp`, mouth `smile open talk`,
`armL/armR {x, y, hand: relaxed|open|point|fist|pinch, over, item}`, `walk`.
