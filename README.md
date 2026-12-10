# TOMORROW — a wordless stickman short (16:9, 62 s)

An original animated short about procrastination, made in the style of self-improvement
animated films: a dark bedroom, a round white-headed hero, a shadow demon with a neon-pink outline,
and one-word title cards.

**Story:** Monday: 10 pages. The shadow under the bed whispers "tomorrow". The pile grows every day
until it is a wall. He drags the shadow into the light, and it turns out to be himself, years older,
still holding the same unopened book. He wakes up on Monday again… and opens the book. **TODAY.**

- Everything is drawn in code (React SVG with Remotion 4); there are no image assets.
- `audio/soundtrack.py` synthesizes the music and every sound effect with numpy/scipy, then two-pass
  loudnorm to -16 LUFS gives `public/soundtrack.wav`.
- Render: `node render.mjs 1 out/preview.mp4` (1080p) or `node render.mjs 2 out/final_4k.mp4` (4K).
- Stills: `OUT=some/dir node scripts_stills.mjs 5 12 40`.
