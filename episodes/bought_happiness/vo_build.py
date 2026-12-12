"""Cut each TTS chunk into per-line clips using the word timings in vo/timings.json.

Writes vo/lines/<chunk>_<i>.wav (mono 44.1 kHz float) and vo/lines.json:
  {chunk: [{"dur": seconds, "real": true|false}, ...]}
Chunks without a recording yet get estimated durations (real=false) so the edit can be laid out.
"""
import json, os, subprocess
import numpy as np
from vo_script import CHUNKS

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
RAW, LINES = os.path.join(HERE, "vo", "raw"), os.path.join(HERE, "vo", "lines")
PAD_IN, PAD_OUT = 0.04, 0.12
PITCH = {"S": 0.80}   # speaker -> pitch factor (the demon sits about 4 semitones lower, same timing)


def decode(path, pitch=1.0):
    af = ["-af", f"rubberband=pitch={pitch}"] if pitch != 1.0 else []
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, *af, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.float32)


def write_wav(path, x):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-", path],
                   input=x.astype(np.float32).tobytes(), check=True)


def estimate(text):
    words = len([w for w in text.split() if not w.startswith("[")])
    return 0.3 + words * 0.36


def main():
    os.makedirs(LINES, exist_ok=True)
    timings = json.load(open(os.path.join(HERE, "vo", "timings.json")))
    out = {}
    for cid, spk, lines in CHUNKS:
        raw = os.path.join(RAW, cid + ".mp3")
        if cid in timings and os.path.exists(raw):
            x = decode(raw, PITCH.get(spk, 1.0)); spans = timings[cid]
            assert len(spans) == len(lines), (cid, len(spans), len(lines))
            out[cid] = []
            for i, (a, b) in enumerate(spans):
                s0, s1 = max(0, int((a - PAD_IN) * SR)), min(len(x), int((b + PAD_OUT) * SR))
                seg = x[s0:s1].copy()
                f = min(len(seg) // 4, int(0.015 * SR))  # tiny fades, no clicks
                if f > 0: seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
                write_wav(os.path.join(LINES, f"{cid}_{i}.wav"), seg)
                out[cid].append({"dur": round(len(seg) / SR, 3), "real": True})
        else:
            out[cid] = [{"dur": round(estimate(t), 3), "real": False} for _, t in lines]
    json.dump(out, open(os.path.join(HERE, "vo", "lines.json"), "w"), indent=1)
    real = sum(1 for v in out.values() for l in v if l["real"]); tot = sum(len(v) for v in out.values())
    print(f"{real}/{tot} lines recorded; missing chunks: {[c for c, v in out.items() if not v[0]['real']]}")


if __name__ == "__main__":
    main()
