"""Speak every line, lay out the timeline. Writes audio/voice.wav (dry), src/timeline.json"""
import numpy as np,json,os,hashlib,pickle,soundfile as sf
from multiprocessing import Pool
from script import S,V
from voice import say,SR,D
C=D+'/cache2'; os.makedirs(C,exist_ok=True)
def job(r):
    id_,who,text,gap,*o=r; o=o[0] if o else {}; mix,sp,pit,fx=V[who]
    f=C+'/'+hashlib.md5(repr((text,o.get('ph'),mix,sp,pit,fx,o.get('speed'),o.get('crop'),3)).encode()).hexdigest()
    if not os.path.exists(f): r=pickle.dumps(say(text,mix,o.get('speed',sp),pit,fx,o.get('ph'),o.get('crop'))); open(f,'wb').write(r)
    return id_,pickle.load(open(f,'rb'))
if __name__=='__main__':
    with Pool(4) as p: AUD=dict(p.map(job,[r for r in S if r[0][0]!='#' and r[2]],chunksize=1))
    t=0; T={'scenes':[],'lines':{}}; out=[]
    for r in S:
        if r[0][0]=='#':
            if T['scenes']: T['scenes'][-1]['t1']=round(t,4)
            T['scenes'].append({'name':r[0][1:],'t0':round(t,4)}); t+=r[1]; continue
        id_,who,text,gap,*o=r; o=o[0] if o else {}
        if text:
            a,g=AUD[id_]; hop=SR/30; env=[float(np.sqrt(np.mean(a[int(i*hop):int((i+1)*hop)]**2))) for i in range(int(len(a)/hop))]
            T['lines'][id_]={'who':who,'t0':round(t,4),'t1':round(t+len(a)/SR,4),'words':[[w,round(t+x,3),round(t+y,3)] for w,(x,y) in zip(o.get('cap',text).split(),g)],'env':[round(e/.2,3) for e in env]}
            out.append((t,a)); t+=len(a)/SR
        else: T['lines'][id_]={'who':who,'t0':round(t,4),'t1':round(t+o['dur'],4),'words':[],'env':[]}; t+=o['dur']
        t+=gap
    T['scenes'][-1]['t1']=round(t,4); T['dur']=round(t,4)
    m=np.zeros(int(t*SR)+SR)
    for a0,a in out: i=int(a0*SR); m[i:i+len(a)]+=a
    sf.write('audio/voice.wav',m,SR); json.dump(T,open('src/timeline.json','w'))
    print('duration',int(t//60),round(t%60,1)); print(' '.join(f"{s['name']}@{s['t0']:.1f}({s['t1']-s['t0']:.1f})" for s in T['scenes']))
