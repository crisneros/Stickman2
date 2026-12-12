"""Register a finished TTS take: python3 vo_add.py CHUNK URL < words.json
Downloads the mp3 to vo/raw/CHUNK.mp3 and stores per-line [start, end] spans in vo/timings.json,
splitting the word list at [pause] markers (audio tags are skipped)."""
import json, os, sys, subprocess
import vo_script

HERE = os.path.dirname(os.path.abspath(__file__))
cid, url = sys.argv[1], sys.argv[2]
AUTO = "--auto" in sys.argv
words = [] if AUTO else json.load(sys.stdin)

SPANS = bool(words) and isinstance(words[0], list)   # stdin may be [[start,end],...] directly
lines, cur = ([None] * len(words) if SPANS else []), []
for w in ([] if SPANS else words):
    t = w["text"].strip()
    if w.get("type") != "word" or not t:
        continue
    if t.startswith("[") and t.endswith("]"):
        if t == "[pause]":
            if cur: lines.append(cur); cur = []
        continue
    cur.append(w)
if cur: lines.append(cur)

def auto_spans(mp3, n):
    """Split at the n-1 longest silences (the [pause] gaps)."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 160; fr = len(x) // hop
    e = np.sqrt((x[:fr * hop].reshape(fr, hop) ** 2).mean(1))
    voiced = e > max(0.012, e.max() * 0.04)
    idx = np.where(voiced)[0]
    gaps = [(idx[i + 1] - idx[i], idx[i], idx[i + 1]) for i in range(len(idx) - 1) if idx[i + 1] - idx[i] > 8]
    cuts = sorted(sorted(gaps, reverse=True)[:n - 1], key=lambda g: g[1])
    if len(cuts) != n - 1:
        sys.exit(f"{cid}: found {len(cuts)+1} segments, need {n}")
    bounds, s0 = [], idx[0]
    for _, a, b in cuts:
        bounds.append([s0, a + 1]); s0 = b
    bounds.append([s0, idx[-1] + 1])
    print("shortest cut gap %.2fs" % (min(g[0] for g in cuts) / 100) if cuts else "")
    spans = [[round(float(a) / 100, 3), round(float(b) / 100 + 0.08, 3)] for a, b in bounds]
    import re
    for (a, b), (_, txt) in zip(spans, chunk[2]):
        nw = len(re.sub(r"\[[^]]*\]", "", txt).split())
        print(f"  {b-a:5.2f}s {nw:2d}w {(b-a)/nw:4.2f}s/w  {txt[:60]}")
    return spans

chunk = next(c for c in vo_script.CHUNKS if c[0] == cid)
expected = len(chunk[2])
out = os.path.join(HERE, "vo", "raw", cid + ".mp3")
if AUTO:
    subprocess.run(["curl", "-sSfL", "-o", out, url], check=True)
    lines = [None] * expected
if len(lines) != expected:
    sys.exit(f"{cid}: got {len(lines)} lines from timings, script has {expected}")

spans = auto_spans(out, expected) if AUTO else words if SPANS else [[round(l[0]["start"], 3), round(l[-1]["end"], 3)] for l in lines]
if not AUTO:
    subprocess.run(["curl", "-sSfL", "-o", out, url], check=True)
path = os.path.join(HERE, "vo", "timings.json")
d = json.load(open(path)); d[cid] = spans
json.dump(d, open(path, "w"), indent=1)
print(cid, spans)
