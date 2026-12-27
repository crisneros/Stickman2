"""Speak every line and lay out the timeline: line starts snap to half beats, scenes last whole pairs of beats, so every cut lands on the beat.
Writes audio/voice.wav (dry) and src/timeline.json"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(1,os.path.join(HERE,'..','broken-things'))
import numpy as np,json,hashlib,pickle,soundfile as sf
from multiprocessing import Pool
from math import ceil
from script import S,V
from voice import say,SR,D
C=D+'/cache2'; os.makedirs(C,exist_ok=True)
def job(r):
    id_,who,text,gap,*o=r; o=o[0] if o else {}; mix,sp,pit,fx=V[who]
    f=C+'/'+hashlib.md5(repr((text,o.get('ph'),mix,sp,pit,fx,o.get('speed'),o.get('crop'),3)).encode()).hexdigest()
    if not os.path.exists(f): r=pickle.dumps(say(text,mix,o.get('speed',sp),pit,fx,o.get('ph'),o.get('crop'))); open(f,'wb').write(r)
    return id_,pickle.load(open(f,'rb'))
if __name__=='__main__':
    os.chdir(HERE)
    with Pool(4) as p: AUD=dict(p.map(job,[r for r in S if r[0][0]!='#'],chunksize=1))
    t=t0=0; bt=.5; T={'scenes':[],'lines':{}}; out=[]
    def close(t):   # end the scene on a whole pair of beats
        T['scenes'][-1]['t1']=round(t0+ceil((t-t0)/(2*bt)-.12)*2*bt,4); return T['scenes'][-1]['t1']
    for r in S:
        if r[0][0]=='#':
            if T['scenes']: t=close(t)
            t0=t; bt=60/r[2]; T['scenes'].append({'name':r[0][1:],'t0':round(t,4),'bpm':r[2]}); t+=r[1]; continue
        id_,who,text,gap,*o=r; o=o[0] if o else {}; a,g=AUD[id_]; h=bt/2
        if gap>=0 and T['lines'] and prev>.2: t=t0+round((t-t0)/h+.18)*h   # snap to the half beat (not when somebody is interrupted)
        hop=SR/30; env=[float(np.sqrt(np.mean(a[int(i*hop):int((i+1)*hop)]**2))) for i in range(int(len(a)/hop))]
        T['lines'][id_]={'who':who,'t0':round(t,4),'t1':round(t+len(a)/SR,4),'words':[[w,round(t+x,3),round(t+y,3)] for w,(x,y) in zip(o.get('cap',text).split(),g)],'env':[round(e/.2,3) for e in env]}
        out.append((t,a)); t+=len(a)/SR+gap; prev=gap
    T['dur']=close(t); m=np.zeros(int(T['dur']*SR)+SR)
    for a0,a in out: i=int(a0*SR); m[i:i+len(a)]+=a
    sf.write('audio/voice.wav',m,SR); json.dump(T,open('src/timeline.json','w'))
    print('duration',int(T['dur']//60),round(T['dur']%60,1)); print(' '.join(f"{s['name']}@{s['t0']:.1f}({s['t1']-s['t0']:.1f})" for s in T['scenes']))
