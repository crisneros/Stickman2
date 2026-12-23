# Style tests

One 12-second moment from *The Thief Who Only Stole Broken Things*, animated in four looks so they can be compared.
The acting, timing and narration are the same in all four. Only the look, the sound effects and the band change.
Everything is made from code: no image, video or paid voice generators.

| # | Look | Drawn by | Drawings per second |
| --- | --- | --- | --- |
| 1 | Clay (3D stop-motion) | Blender's Cycles, from Python | 12 |
| 2 | Cut paper | Node canvas | 12 |
| 3 | Watercolor storybook | Node canvas | 12 |
| 4 | 1930s black-and-white cartoon | Node canvas | 12, plus film grain at 24 |

| File | What it does |
| --- | --- |
| `src/chor.js` | The performance: steps, looks, arms, camera, captions. Shared by every look. |
| `src/clay.py` | Look 1: lights, camera, render. `claykit.py` makes the clay, `claywren.py` the thief, `clayhouse.py` the house |
| `src/claytext.py`, `src/claypost.js` | Clay title card and caption letters, then the glow and captions on top of the frames |
| `src/paper.js` | Look 2 |
| `src/water.js`, `src/wash.js` | Look 3, and the paint kit behind it (pigment, wet edges, ink) |
| `src/hose.js` | Look 4: rubber-hose drawing, dancing props, old-film wear |
| `src/puppet.js`, `src/set2d.js` | The thief and the house for the flat looks |
| `src/cards.js` | Title cards for looks 2 to 4 |
| `src/sound.py`, `src/mix_limit.py` | Four bands, four sets of effects, one narrator. Uses the sound tools in `../broken-things` |
| `render2d.js`, `src/still.js` | Render a flat look, or make a sheet of single frames |
| `reel.js` | Joins title cards, scenes, the side-by-side part and the question |
| `src/get_fonts.py` | Fetches the free fonts |

## Rebuild

First install what `../broken-things/README.md` lists (including its sounds and voice model), then:

    ln -s ../broken-things/node_modules node_modules
    pip install fonttools brotli && python3 src/get_fonts.py fonts      # free fonts (SIL Open Font License)
    export STYLE_FONTS=$PWD/fonts W=$PWD/work

    # looks 2 to 4 (under a minute each on 4 cores)
    for s in paper water hose; do node render2d.js $s $W/$s 2; node src/cards.js $s $W/cards; done
    NOIRIS=1 node render2d.js hose $W/hose 2 6.25 hose_open

    # look 1 (pip install bpy, Python 3.13; about 22 seconds per full frame on 4 cores)
    mkdir -p $W/clay-tmp $W/clay && cp fonts/fredoka-700-normal.ttf $W/clay-tmp/fred.ttf && export CLAY_TMP=$W/clay-tmp
    node src/chor.js 12 > src/chor.json
    python src/clay.py $W/clayframes 0-83 100 8          # full frames while the camera moves (frames that exist are skipped)
    python src/clay.py $W/clayframes 88-88 100 8
    python src/clay.py $W/clayframes 90-108 100 8
    python src/clay.py $W/clayframes 84-89 100 8 hold 88     # camera still: only what moved, put together by claypost.js
    python src/clay.py $W/clayframes 109-143 100 8 hold 108
    python src/clay.py $W/sign 16-143 100 8 sign         # second pass, only the PRICELESS sign, sharp enough to read
    python src/claytext.py cap $W/cap 100 24
    python src/claytext.py card $W/claycard 100 8
    export CLAY_FRAMES=$W/clayframes CLAY_CAP=$W/cap CLAY_SIGN=$W/sign
    node src/claypost.js $CLAY_FRAMES $CLAY_CAP $W/clay/clay.mkv
    ffmpeg -framerate 12 -i $W/claycard/%04d.png -c:v libx264 -qp 6 -pix_fmt yuv444p $W/cards/clay_card.mkv

    # sound and reel
    python3 src/sound.py
    mkdir -p dist && node reel.js $W audio/reel.wav dist/four-styles.mp4
