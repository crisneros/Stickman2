"""python3 engine/assemble.py <episode>: align 4 narration parts, add dramatic pauses, join -> voice.{json,wav} + captions.srt"""
import json,re,subprocess,sys,numpy as np,soundfile as sf
EP=sys.argv[1]; D=f"episodes/{EP}/audio/"; SR=48000
ps=[subprocess.Popen([sys.executable,"engine/align.py",f"{D}{i}.mp3",f"{D}{i}.txt",f"out/p{i}.wav",f"out/p{i}.json",".2","1.0"],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for i in range(4)]
for i,p in enumerate(ps):
    o=p.communicate()[0]; print(i,o.split("\n")[0])
    if p.returncode: sys.exit(o)
k=lambda s: re.sub(r"[^a-z']","",s.lower())
# (part, phrase, nth, seconds of silence BEFORE the phrase)
H=json.load(open(f"episodes/{EP}/holds.json")); HOLD=H["hold"]; GAP=H["gap"]   # gap: silence before each part
W=[];A=[];t=0.
for i in range(4):
    a,_=sf.read(f"out/p{i}.wav"); ws=json.load(open(f"out/p{i}.json"))["words"]; ins={0:GAP[i]}
    for p,ph,n,s in HOLD:
        if p!=i: continue
        q=[k(x) for x in ph.split()]; hits=[j for j in range(len(ws)) if [k(w["w"]) for w in ws[j:j+len(q)]]==q]
        ins[hits[n-1]]=ins.get(hits[n-1],0)+s
    pos=0
    for j,w in enumerate(ws):
        if j in ins:
            # cut at the quietest 10 ms between the two words
            if j==0: c=0
            else:
                lo,hi=int((ws[j-1]["e"]-.12)*SR),int((w["s"]+.06)*SR); h=480; e=[(np.abs(a[x:x+h]).mean(),x) for x in range(lo,max(lo+1,hi),h)]; c=min(e)[1]
            A.append(a[pos:c]); t+=(c-pos)/SR; A.append(np.zeros(int(ins[j]*SR))); t+=int(ins[j]*SR)/SR; pos=c
        W.append(dict(w=w["w"],s=round(t+max(0,w["s"]-pos/SR),3),e=round(t+w["e"]-pos/SR,3),p=i))
    A.append(a[pos:]); t+=(len(a)-pos)/SR
y=np.concatenate(A); f=480
sf.write(f"episodes/{EP}/voice.wav",y,SR)
n=int(len(y)/SR*30)+1; h=SR//30; env=np.array([np.sqrt((y[j*h:(j+1)*h]**2).mean()+1e-12) if j*h<len(y) else 0 for j in range(n)]); env=np.minimum(1,env/np.percentile(env,90))
json.dump(dict(duration=len(y)/SR,words=W,env=[round(float(e),3) for e in env]),open(f"episodes/{EP}/voice.json","w"))
# captions
ts=lambda x: f"{int(x//3600):02}:{int(x//60%60):02}:{int(x%60):02},{int(x%1*1000):03}"
L=[];cur=[]
for j,w in enumerate(W):
    cur.append(w)
    if re.search(r"[.!?]$",w["w"]) or (len(cur)>=9 and re.search(r"[,:]$",w["w"])) or len(cur)>=12 or j==len(W)-1: L.append(cur);cur=[]
open(f"episodes/{EP}/captions.srt","w").write("\n".join(f"{i+1}\n{ts(c[0]['s'])} --> {ts(max(c[-1]['e'],c[0]['s']+.5) if i+1==len(L) else min(L[i+1][0]['s'],max(c[-1]['e'],c[0]['s']+.5)+.2))}\n{' '.join(w['w'] for w in c)}\n" for i,c in enumerate(L)))
print("total",round(len(y)/SR,1),"s,",len(W),"words"); print(" ".join(f"{w['s']:.1f}:{w['w']}" if re.search(r"[.!?:]$",W[j-1]["w"]) else w["w"] for j,w in enumerate(W)))
