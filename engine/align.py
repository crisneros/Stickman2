"""Tighten pauses, speed up slightly, then force-align the known script.
usage: align.py raw.mp3 script.txt out.wav out.json [max_pause=0.2] [tempo=1.06]"""
import sys, json, re, subprocess, numpy as np, soundfile as sf
from pocketsphinx import Decoder
raw, script, outw, outj = sys.argv[1:5]
PAUSE = float(sys.argv[5]) if len(sys.argv) > 5 else .2
TEMPO = float(sys.argv[6]) if len(sys.argv) > 6 else 1.06
SR = 48000
def pcm(args, sr): return np.frombuffer(subprocess.run(["ffmpeg","-v","error",*args,"-ac","1","-ar",str(sr),"-f","s16le","-"],capture_output=True,check=True).stdout, np.int16)/32768
x = pcm(["-i",raw], SR)
h = SR//100; n = len(x)//h
db = 20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6)
quiet = db < db.max()-36
keep, i = [], 0
while i < n:
    j = i
    while j < n and quiet[j] == quiet[i]: j += 1
    L = j-i; m = int(PAUSE*100)
    if quiet[i] and L > m: keep += [(i, i+m//2), (j-(m-m//2), j)]
    else: keep.append((i, j))
    i = j
y = np.zeros(0); f = SR//200
for a,b in keep:
    s = x[a*h:b*h].copy()
    if len(y) > f and len(s) > f:
        r = np.linspace(0,1,f); y[-f:] = y[-f:]*(1-r)+s[:f]*r; s = s[f:]
    y = np.concatenate([y,s])
sf.write(outw+".tmp.wav", y, SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",outw+".tmp.wav","-af",f"rubberband=tempo={TEMPO}","-ar",str(SR),outw],check=True)
a16 = (pcm(["-i",outw],16000)*32767).astype(np.int16)
orig = open(script).read().split(); toks = [re.sub(r"[^a-z']","",w.lower()) for w in orig]
d = Decoder(samprate=16000, loglevel="FATAL"); d.add_word("hoodie", "HH UH D IY", True)
for t in toks:
    if d.lookup_word(t) is None: print("NOT IN DICT:", t)
d.set_align_text(" ".join(toks)); d.start_utt(); d.process_raw(a16.tobytes(), full_utt=True); d.end_utt()
seg = [(re.sub(r"\(\d+\)","",s.word), s.start_frame/100, s.end_frame/100) for s in d.seg() if not s.word.startswith(("<","["))]
assert [s[0] for s in seg] == toks, "alignment mismatch"
FPS=30; N=int(len(a16)/16000*FPS)+1
env=np.array([np.sqrt(np.mean((a16[int(k*16000/FPS):int((k+1)*16000/FPS)]/32768)**2)+1e-12) for k in range(N)])
env=np.minimum(1,env/np.percentile(env,90))
json.dump(dict(duration=len(a16)/16000,words=[dict(w=o,s=s[1],e=s[2]) for o,s in zip(orig,seg)],env=[round(float(e),3) for e in env]),open(outj,"w"))
print(len(a16)/16000,"s", round(len(toks)/(len(a16)/16000)*60),"wpm")
print(" ".join(f"{s[1]:.2f}:{o}" for o,s in zip(orig,seg)))
