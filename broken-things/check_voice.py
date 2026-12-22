"""Recognise every spoken line and list the ones that were not understood word for word."""
import soundfile as sf,json,ears
from multiprocessing import Pool
def init(): global A; A=ears.asr()
def job(r): i,a,sr,tx=r; h=A(a,sr); return i,tx,h,ears.wer(tx,h)
if __name__=='__main__':
    T=json.load(open('src/timeline.json')); v,sr=sf.read('audio/voice.wav')
    J=[(i,v[int(l['t0']*sr):int(l['t1']*sr)],sr,' '.join(w[0] for w in l['words'])) for i,l in T['lines'].items() if l['words']]
    with Pool(4,init) as p: R=p.map(job,J,chunksize=4)
    bad=[r for r in R if r[3]>0]; print(len(R),'lines,',len(bad),'with a difference')
    for i,t,h,w in bad: print(f'{i} {w:.2f}\n   said: {t}\n  heard: {h}')
