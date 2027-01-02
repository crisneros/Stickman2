"""voice.py AUDIO_DIR [tempo]: trims pauses in vo.mp3 -> v.wav, aligns script.txt -> w.json (word times; [spoken|DISPLAY] sets caption text)"""
import sys,os,re,json,subprocess
import numpy as np, soundfile as sf
from pocketsphinx import Decoder
os.chdir(sys.argv[1]); tempo=sys.argv[2] if len(sys.argv)>2 else '1.07'
pcm=lambda f,sr,fmt='f32le':subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f',fmt,'-'],capture_output=True).stdout
x=np.frombuffer(pcm('vo.mp3',48000),'f4'); h=480; q=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)])<.008
out=[];i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]: j+=1
    s=x[i*h:j*h]
    if q[i]:
        k=4 if i==0 else min(j-i,17 if j-i<60 else 26)
        if j-i>k: a=k*h//2; s=np.r_[s[:a],s[-a:]]
    out.append(s);i=j
sf.write('vt.wav',np.concatenate(out),48000); subprocess.run(['ffmpeg','-v','error','-y','-i','vt.wav','-af','rubberband=tempo='+tempo,'v.wav'],check=True); os.remove('vt.wav')
G=[((m[1] or m[3]),(m[2] or m[3])) for m in re.finditer(r'\[([^|]+)\|([^\]]+)\]|(\S+)',open('script.txt').read())]
# a closing quote right after ] is its own token: glue it on
G=[g for g in G if re.search(r'[A-Za-z]',g[0])]
cl=[[re.sub(r"[^a-z']",'',w.lower()) for w in g[0].split()] for g in G]; flat=sum(cl,[])
d=Decoder(samprate=16000,loglevel='FATAL'); X={"button's":'B AH T AH N Z',"beard's":'B IH R D Z','homeboy':'HH OW M B OY',"homeboy's":'HH OW M B OY Z','ski':'S K IY',"rent's":'R EH N T S',"shower's":'SH AW ER Z',"toilet's":'T OY L AH T S','cellmate':'S EH L M EY T'}
for w in set(flat):
    if d.lookup_word(w) is None: assert w in X,('add pronunciation',w); d.add_word(w,X[w],True)
d.set_align_text(' '.join(flat)); d.start_utt(); d.process_raw(pcm('v.wav',16000,'s16le'),full_utt=True); d.end_utt()
S=[(s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if not s.word.startswith(('<','['))]; assert len(S)==len(flat),(len(S),len(flat))
W=[];i=0
for g,c in zip(G,cl): W.append([S[i][0],S[i+len(c)-1][1],g[1]]); i+=len(c)
json.dump(W,open('w.json','w')); print(sf.info('v.wav').duration,' '.join(f'{a:.2f}:{w}' for a,b,w in W))
