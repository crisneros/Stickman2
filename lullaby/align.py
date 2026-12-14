import json, re, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder
tl=json.load(open('timeline.json')); out=[]
for l in tl['lines']:
    a,sr=sf.read(f"audio/l{l['i']:02d}.wav"); a16=resample_poly(a,2,3)
    if l['i']==12: a16=resample_poly(a16,118,100)  # whisper slowed
    pcm=(np.clip(a16,-1,1)*32767).astype(np.int16).tobytes()
    words=re.findall(r"[A-Za-z']+",l['text'])
    d=Decoder(samprate=16000)
    for ww,p in {'hummed':'HH AH M D','hums':'HH AH M Z'}.items():
        if d.lookup_word(ww) is None: d.add_word(ww,p,True)
    d.set_align_text(' '.join(w.lower() for w in words))
    d.start_utt(); d.process_raw(pcm,full_utt=True); d.end_utt()
    segs=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if s.word not in('<s>','</s>','<sil>','(NULL)')]
    if len(segs)!=len(words): print('MISMATCH',l['i'],segs); 
    for w,(sw,s,e) in zip(words,segs): out.append({'w':w,'s':round(l['start']+s,3),'e':round(l['start']+e,3),'line':l['i']})
json.dump(out,open('words.json','w'),indent=0); print(len(out)); print(out[:6])
