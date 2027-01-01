"""Align the 4 narration parts, insert dramatic pauses, join -> episodes/full/voice.{json,wav} + .srt (run from repo root)"""
import json,re,subprocess,sys,numpy as np,soundfile as sf
D="episodes/full/audio/"; SR=48000
ps=[subprocess.Popen([sys.executable,"engine/align.py",f"{D}{i}.mp3",f"{D}{i}.txt",f"out/p{i}.wav",f"out/p{i}.json",".2","1.0"],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for i in range(4)]
for i,p in enumerate(ps):
    o=p.communicate()[0]; print(i,o.split("\n")[0])
    if p.returncode: sys.exit(o)
k=lambda s: re.sub(r"[^a-z']","",s.lower())
# (part, phrase, nth, seconds of silence BEFORE the phrase)
HOLD=[(1,"One hour later",1,.25),(1,"So what happens",1,.3),(1,"The woman stands",1,.5),(1,"becomes zero",1,.35),(1,"You run",1,.35),(1,"And you stop",1,.5),(1,"Why are we",1,.4),(1,"The light is",1,.45),
 (2,"He laughs",1,.45),(2,"Good morning",1,.25),(2,"The guard picks",1,.35),(2,"Only half",1,.3),(2,"You run down",1,.35),(2,"And then you get",1,.4),(2,"The coffee machine",1,.35),(2,"You read",1,.4),(2,"It crashes",1,.5),(2,"I have savings",1,.3),(2,"Three dollars",2,.4),
 (3,"No",1,.2),(3,"Balance check",1,.25),(3,"becomes seventeen",1,.35),(3,"Ten seconds",1,.4),(3,"Two",2,.35),(3,"Zero dollars",1,.9),(3,"And the clock",1,.6),(3,"You are now",1,1.3),(3,"He found",1,.45),(3,"And the watch",1,.3),(3,"That evening",1,.9),(3,"When you can",1,.5),(3,"And how many",1,.5),(3,"It's your dime",1,.6),(3,"One",2,1.0),(3,"Three weeks later",1,1.6),(3,"It turns out",1,.3),(3,"You both",1,.4),(3,"Then he looks",1,.9),(3,"And he stops",1,.5),(3,"What",1,.4),(3,"You don't have",1,.6),(3,"You have a countdown",1,.7)]
GAP=[0,1.3,.9,.6]   # silence before each part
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
sf.write("episodes/full/voice.wav",y,SR)
n=int(len(y)/SR*30)+1; h=SR//30; env=np.array([np.sqrt((y[j*h:(j+1)*h]**2).mean()+1e-12) if j*h<len(y) else 0 for j in range(n)]); env=np.minimum(1,env/np.percentile(env,90))
json.dump(dict(duration=len(y)/SR,words=W,env=[round(float(e),3) for e in env]),open("episodes/full/voice.json","w"))
# captions
ts=lambda x: f"{int(x//3600):02}:{int(x//60%60):02}:{int(x%60):02},{int(x%1*1000):03}"
L=[];cur=[]
for j,w in enumerate(W):
    cur.append(w)
    if re.search(r"[.!?]$",w["w"]) or (len(cur)>=9 and re.search(r"[,:]$",w["w"])) or len(cur)>=12 or j==len(W)-1: L.append(cur);cur=[]
open("episodes/full/captions.srt","w").write("\n".join(f"{i+1}\n{ts(c[0]['s'])} --> {ts(max(c[-1]['e'],c[0]['s']+.5) if i+1==len(L) else min(L[i+1][0]['s'],max(c[-1]['e'],c[0]['s']+.5)+.2))}\n{' '.join(w['w'] for w in c)}\n" for i,c in enumerate(L)))
print("total",round(len(y)/SR,1),"s,",len(W),"words"); print(" ".join(f"{w['s']:.1f}:{w['w']}" if re.search(r"[.!?:]$",W[j-1]["w"]) else w["w"] for j,w in enumerate(W)))
