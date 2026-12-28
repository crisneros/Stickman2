# The Man Whose Shadow Quit

A 12m44s cartoon in the style of the 1930s, made entirely from code: no image, video or paid voice generators.

Norman Gray says "maybe later" to everything. One Monday morning his shadow hands in its notice.

| File | What it does |
| --- | --- |
| `script.py` | The script, pauses, tempo of each scene and voice cast. Edit lines here. |
| `tts.py` | Speaks each line with Kokoro (free, offline). Lines start on the beat. Saves word times to `src/timeline.json` |
| `src/ink.js` | Drawing kit: ink lines, rubber-hose arms, camera, light, shadows |
| `src/people.js`, `src/props.js`, `src/sets.js` | The characters, the things and the places |
| `src/scenes1.js` to `src/scenes8.js` | The scenes, timed to spoken words and to the beat |
| `src/film.js` | Scene order, captions with the bouncing ball, old-film look, sound cue list |
| `score.py` | The music. Uses the small sequencer in `../broken-things/band.py` |
| `sfx.py`, `get_sounds.py` | Sound effects: recordings from mixkit.co plus synthesis |
| `vox.py` | Small wordless voices (oof, ow, tee-hee) |
| `mix.py` | Final soundtrack, -16 LUFS. Old-radio sound that opens up at the dance |
| `render.js`, `srt.js`, `src/frame.js` | Render the film in 10-second pieces, write captions, make a sheet of single frames |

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
    mkdir -p dist/v && for w in 0 1 2 3; do CRF=15 node render.js dist/v $w 4 & done; wait
    # then join dist/v/c*.mp4 with ffmpeg concat, encode, and add audio/mix.wav
    node srt.js dist/the-man-whose-shadow-quit.srt

`render.js` skips pieces that already exist, so after a change delete only the 10-second pieces it touches.

Check single frames with `node src/frame.js sheet.jpg open:6.2 dance:31 --film`.

## Sounds

The recorded effects are used under the [Mixkit Sound Effects Free License](https://mixkit.co/license/modal/sfxFree/).
It covers commercial use without credit, but not passing the files on, so they are downloaded by `get_sounds.py` and not stored here.
