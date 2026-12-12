---
name: "flat-drama-cartoons"
description: "Make flat 2D cartoon drama/story videos and thumbnails: big rounded heads, thick dark outlines, heavy-lidded eyes, thick brows, mitten hands, dark moody rooms with glowing doorways, bold red/white condensed titles. Rendered locally to 16:9 MP4 with pycairo + ffmpeg. Use for relationship/family drama, body-swap, revenge, 'he found out…' style story episodes, their thumbnails, or when the user asks for this flat drama cartoon look."
---

# Flat Drama Cartoons

A storytime-drama cartoon look: simple flat characters who act mostly with their eyes and brows,
dark blue/teal rooms lit by warm doorways and lamps, hard cuts, slow push-ins, and huge
outlined thumbnail titles. Everything is drawn in code, so it needs no image assets.

## Bundled files (use these, don't rewrite from scratch)
- `scripts/engine.py`: the whole kit.
  - Cast: `make_char(name, skin, hair, hairstyle, top, outfit, shirt, pants, stubble, build)`, with palettes `SKIN`, `HAIR`, `COL`.
    - hairstyle: `short, curly, spiky, long, bun, bald`
    - outfit: `sweater, hoodie, cardigan, jacket, tshirt`
  - `character(c, spec, x, y, s, t, expr, pose, look, talking, sweat, walk, prop, flip, blinks)` draws a person with feet at (x, y). s=1 is about 720px tall. For a waist-up close-up use s≈1.5 with y≈1460, and for a face close-up use s≈2.4 with y≈2050.
  - `EXPR`: neutral, unimpressed, angry, furious, shocked, scared, sad, crying, smug, happy, smile, confused, tired.
  - `POSES`: idle, hips, cheeks, head, crossed, point_r, point_l, point_out, wave, shrug, phone, phone_ear, facepalm, fists, beg.
  - Animation helpers: `pose_track(t, [(0,"idle"),(1.2,"point_r")])` (eased), `expr_track(t, [...])` (hard switch), `pose_blend`.
  - Sets: `hallway(c,t,door_x,open_door)`, `living_room`, `kitchen(c,t,fridge_open,fridge_items)`, `street_night`, `empty_room(c,t,dawn)` (bare room with a big window, night→dawn; `EMPTY_WIN` gives the window rect for reflections). Floor line is `FLOOR=880`.
  - `character(..., seated=True)` sits the character cross-legged on the floor. `prop="phone"` / `"phone_off"`.
  - Props (bottom-centre at x, y): `box(open_flaps)`, `tv(on)`, `gaming_pc`, `sneaker`, `shirt`, `mattress`, `small_table`.
  - Doppelganger / inner-voice character: `shadow_clone(spec)` (near-black copy, red irises). For a smoke demon, see `shadow()` in `episodes/bought_happiness/episode.py`: the clone drawn with a cartoon-cloud mane (`_cloud`: one outline under one fill over a ring of circles), horns, ember eye glow, and legs dissolved into a swaying cloud tail. For a demonic voice, use a deep library voice and `PITCH = {"S": 0.80}` in `vo_build.py` (rubberband, same timing). `ghost(c, alpha, fn)` draws anything translucent (fade-ins, window reflections clipped to `EMPTY_WIN`).
  - Phones: `phone_closeup(c, t, screen_fn, skin, sleeve, buzz)` gives a full-frame hand-held phone; `screen_fn(c, x, y, w, h)` draws the screen using `screen_text()` and `ui_button()`. `toast()` is a notification banner that slides in and then leaves up or swipes away.
  - Overlays: `title()` (thumbnail text, white + `RED`), `bubble()` (auto-sized, typed on, with a tail to the mouth; wraps past `max_w` and clamps itself on screen), `caption()` (bottom narration subtitle that wraps long lines onto two), `impact()` (big "WHAT?!" pop with shake), `flash()`.
  - Rendering: `Shot(dur, scene, overlay, zoom, focus, shake)`, `render()`, `contact_sheet()`, `still()`, and `main(shots, out, thumb, audio)`. `main` gives you the CLI: `qc | thumb | stills t.. | full`.
- `scripts/setup_fonts.sh`: installs Anton (titles) and Inter (bubbles and captions). **Run it first in a fresh session.** Without Anton, cairo silently falls back to a plain font.
- `examples/episode_demo.py`: a 19s, 5-shot episode with a thumbnail that uses every set. Copy it as the template for new episodes.
- Full-length reference: `episodes/bought_happiness/episode.py` in the repo root is a 5-minute, 54-shot story with a full multi-voice voiceover (narrator + 3 character voices), every shot timed to its recorded lines. It shows long caption-driven storytelling, phone UI screens, notifications, a shadow doppelganger, box piles that grow and shrink over a shot, and a moral card. Private engine helpers such as `_glow` need an explicit import.
- Requirements: `pip install pycairo numpy` and ffmpeg.

## Rules
- **Original characters and stories only.** Match the *style*, never copy a specific channel's characters, episode, thumbnail layout or name. Invent names, looks and plots.
- Output 1920x1080, 30fps, H.264 CRF 18, yuv420p. The stage is 16:9 only, and the sets are drawn for 1920x1080.
- Always run `qc` and look at the contact sheet before the full render. Check that bubbles don't cover faces, titles don't cover heads, and nothing important is cut off the frame edge. A character caught mid-blink in a QC frame is fine.
- Keep the engine untouched for one-off scenes. Put episode code in the working directory (`sys.path.insert` to the skill's `scripts/`). Improve `engine.py` only for reusable features, such as a new set, pose or hairstyle.

## Style bible
- **Characters:** a big rounded-square head that tapers to a soft chin; a rectangular neck; a trapezoid torso; tube arms with round mitten hands; thick near-black outlines (`LINE`). Skin gets one soft radial shade on the face. Clothing gets one hard darker side.
- **Faces carry the acting:** white almond eyes, brown irises, and a heavy upper-lid line. Half-closed lids read as annoyed, smug or done. Brows are thick round-cap strokes, with inner/outer lift controlling the emotion. The nose is a small hook, and mouths are simple (line, frown, small open "o" with a pink tongue, or grin). Use stubble dots on rougher characters and sweat drops when panicking.
- **Every character needs a distinct silhouette and colour:** hair shape plus a signature top colour (mustard hoodie, red cardigan, olive jacket…).
- **Sets are dark and desaturated** (navy plank walls, teal tiles, night windows), each with one warm light source (a doorway, lamp or streetlight) that spills onto the floor. Always finish with a vignette and light grain (`main` adds both).
- **Camera:** every shot gets a slow push-in (1.0→1.06–1.12). Use hard cuts between shots, with a fade only at the start and end. Use a camera `shake` plus `impact()` on reveals.
- **Staging:** an argument is two characters facing each other (`look` toward the other), with one in the foreground at waist-up scale and the other full-body in a doorway. Reactions get a face close-up. Narration goes in `caption()`, and dialogue in `bubble()`.
- **Thumbnails:** a 2–3 word title in Anton, white plus one red word, top-left, rotated slightly. Show the shocked character big in the foreground and the antagonist calm and unimpressed in the background light.

## Workflow
1. **Intake:** premise, length, characters (or invent them), and whether there's a voiceover/script. Default is a short 15–30s episode plus a thumbnail.
2. **Script and shot list:** 2–5s per shot. For each shot write: set, who's in frame (scale and position), expression and pose changes with times, dialogue bubbles or captions, and any impact word or shake.
3. **Build** `episode.py` from `examples/episode_demo.py`: cast → `sN(c,t)` scene functions → `oN(c,t)` overlay functions → `SHOTS` → `thumbnail(c)`.
4. **QC:** `python3 episode.py qc` and `python3 episode.py thumb`, then look at both and fix any problems.
5. **Render:** `python3 episode.py` (about 1.5s of compute per second of video).
   - **Narrated scripts** (a story told in short lines): give each line its own `caption()` and allow about 14 characters per second (minimum 1.6s). Put spoken lines in `bubble()`. Group 1–4 lines per shot, and cut to a phone close-up whenever the script mentions the phone or a screen.
6. **Audio (optional), voiceover pipeline** (copy it from `episodes/bought_happiness/`):
   - `vo_script.py`: `VOICES` (one voice per speaker) and `CHUNKS`, each a run of consecutive lines by one speaker, given as `(shot_key, text)` with optional `[tags]`. A chunk becomes one TTS generation, its lines joined with ` [pause] `. Long single-voice chunks keep the delivery consistent and cost fewer calls.
   - Generate each chunk with the TTS connector (ElevenLabs `eleven_v4` takes `[whispers]`, `[angry]` and similar tags). The run status returns word timings. `vo_add.py CHUNK URL` downloads the take and stores the per-line `[start, end]` spans in `vo/timings.json`. Pipe it the word list, the spans directly, or pass `--auto` to split on the longest silences. Word timings are the most reliable: sentence gaps inside a line can be longer than the gaps the model leaves for `[pause]`.
   - `vo_build.py` cuts the lines into `vo/lines/*.wav` plus `vo/lines.json`. Missing chunks get estimated durations, so the edit can be built before all the audio exists.
   - In the episode, the shot length is the sum of its line durations plus lead, gaps and tail. Captions and bubbles use the real line times, and `talking=` follows the speaker's own line. `build_audio()` levels every line to the same loudness (voices and takes differ by more than 10 dB), places it, then soft-limits the mix. The final mux applies `loudnorm=I=-16`.
   - Gotcha: NumPy 2 promotes `float32_array / np.tanh(x)` to float64. Cast back with `.astype(np.float32)` before piping raw `f32le` to ffmpeg, or the track turns into noise.
7. **Deliver** with SendUserFile: the MP4 and thumbnail, captioned with resolution, length and whether there's audio.
