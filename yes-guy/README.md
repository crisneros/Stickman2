# The Guy Who Always Said Yes

A 10m46s cartoon made entirely from code: no image, video or paid voice generators.

| File | What it does |
| --- | --- |
| `script.py` | The script, pauses and voice cast. Edit lines here. |
| `tts.py` | Speaks each line with Kokoro (free, offline) and saves word times to `src/timeline.json` |
| `src/engine.js` | Characters, props, camera, lip-sync |
| `src/scenes1.js`, `src/scenes2.js` | The scenes, timed to spoken words |
| `src/film.js` | Captions, YES counter, transitions, sound cue list |
| `audio.py` | Synthesises the music and sound effects, mixes with the voice |
| `render.js` | Renders video chunks |

## Rebuild

    npm install
    pip install kokoro-onnx onnx scipy soundfile
    # put kokoro-v1.0.onnx (as k.onnx) and voices-v1.0.bin (as voices.bin), from the
    # thewh1teagle/kokoro-onnx GitHub release model-files-v1.0, in $KOKORO_DIR
    python3 tts.py
    node -e "require('fs').writeFileSync('audio/cues.json',JSON.stringify(require('./src/film.js').cues()))"
    python3 audio.py
    mkdir -p out && for w in 0 1 2 3; do node render.js out 60 1 $w 4 & done; wait   # scale 2 = 4K
    # then join out/c*.mp4 with ffmpeg concat and add audio/mix.wav

Check single frames with `node frame.js sheet.jpg 12.5 60 300`.
