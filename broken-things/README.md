# The Thief Who Only Stole Broken Things

An 11m20s cartoon made entirely from code: no image, video or paid voice generators.

| File | What it does |
| --- | --- |
| `script.py` | The script, pauses and voice cast. Edit lines here. |
| `voice.py`, `tts.py` | Speak each line with Kokoro (free, offline). Save word times to `src/timeline.json` |
| `src/engine.js`, `src/props.js` | Characters, faces, lip-sync, camera, lighting, props |
| `src/sets.js`, `src/sets2.js`, `src/kit.js` | Places (town, station, workshop, hill) and shared helpers |
| `src/scenes1.js` to `src/scenes6.js` | The scenes, timed to spoken words |
| `src/film.js` | Scene order, captions, transitions, sound cue list |
| `src/tune.json` | Otto's carousel tune, shared by the picture and the music |
| `band.py`, `score.py` | The music: a small sequencer and the score written for it |
| `hum.py`, `vox.py` | Otto's humming, the scream, and other wordless voices |
| `sfx.py`, `sounds.py`, `get_sounds.py` | Sound effects: recordings from mixkit.co plus synthesis |
| `mix.py` | Final soundtrack, -16 LUFS |
| `ears.py`, `check_voice.py` | Listening checks (optional) |
| `render.js`, `srt.js`, `frame.js` | Render video chunks, write captions, make a sheet of single frames |

## Rebuild

    npm install
    apt install ffmpeg fluidsynth fluid-soundfont-gm
    pip install kokoro-onnx onnx onnxruntime scipy soundfile pyworld mido
    # put kokoro-v1.0.onnx (as k.onnx) and voices-v1.0.bin (as voices.bin), from the
    # thewh1teagle/kokoro-onnx GitHub release model-files-v1.0, in models/ (or set KOKORO_DIR)
    python3 tts.py
    python3 score.py
    python3 get_sounds.py
    node -e "require('fs').writeFileSync('audio/cues.json',JSON.stringify(require('./src/film.js').cues()))"
    python3 vox.py
    python3 mix.py --all
    mkdir -p dist/v && for w in 0 1 2 3; do node render.js dist/v 60 1 $w 4 & done; wait   # scale 2 = 4K
    # then join dist/v/c*.mp4 with ffmpeg concat and add audio/mix.wav

`render.js` skips chunks that already exist, so after a change delete only the 20-second chunks it touches.

Check single frames with `node frame.js sheet.jpg 12.5 otto:3 lights:30`.

## Sounds

The recorded effects are used under the [Mixkit Sound Effects Free License](https://mixkit.co/license/modal/sfxFree/).
It covers commercial use without credit, but not passing the files on, so they are downloaded by `get_sounds.py` and not stored here.
