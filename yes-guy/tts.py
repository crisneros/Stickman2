"""Speak every line with Kokoro, read exact word times from the model's own durations, lay out the timeline."""
import onnx,onnxruntime as ort,numpy as np,json,re,os,sys,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
from fractions import Fraction
from kokoro_onnx.tokenizer import Tokenizer
from script import S,V
D=os.environ.get('KOKORO_DIR','/tmp/claude-0/s/290383206772/scratchpad/models'); SR=24000
P=D+'/k_dur.onnx'
if not os.path.exists(P):
    m=onnx.load(D+'/k.onnx'); m.graph.output.append(onnx.helper.make_empty_tensor_value_info('/encoder/Clip_output_0')); onnx.save(m,P)
so=ort.SessionOptions(); so.intra_op_num_threads=1; s=ort.InferenceSession(P,so); vo=np.load(D+'/voices.bin'); tk=Tokenizer()
def say(text,who,o):
    v,sp,pit,fx=V[who]; sp=o.get('speed',sp)
    lang='en-gb' if v[0]=='b' else 'en-us'
    words=text.split(); ph=o.get('ph') or tk.phonemize(text,lang)
    ids=tk.tokenize(ph); st=vo[v][len(ids)]
    a,d=s.run(['audio','/encoder/Clip_output_0'],{'tokens':[[0,*ids,0]],'style':st.astype(np.float32),'speed':np.array([sp],np.float32)})
    a=a.squeeze(); d=d.squeeze(); t=np.concatenate([[0],np.cumsum(d)]); t=t/t[-1]*len(a)/SR
    # word groups by phoneme spaces
    keep=[c for c in ph if c in tk.vocab]; g=[];cur=None
    for i,c in enumerate(keep):
        if c==' ': cur=None; continue
        if cur is None: cur=[t[i+1],t[i+2]]; g.append(cur)
        if c not in '.,!?:;—…': cur[1]=t[i+2]
    if len(g)!=len(words):   # espeak joined some words: anchor on punctuation, spread by length inside each phrase
        def seg(ws):
            r=[[]]
            for i,w in enumerate(ws):
                r[-1].append(i)
                if w[-1] in '.,!?:;': r.append([])
            return [x for x in r if x]
        sw,sg=seg(words),seg([w for w in ''.join(keep).split(' ') if w])
        if len(sw)!=len(sg): print('loose align',text[:60]); sw=[list(range(len(words)))]; sg=[list(range(len(g)))]
        q=[]
        for x,y in zip(sw,sg):
            if len(x)==len(y): q+=[g[i] for i in y]; continue
            L=np.cumsum([0]+[len(words[i])+1 for i in x]); L=L/L[-1]; e=g[y[0]][0]+L*(g[y[-1]][1]-g[y[0]][0])
            q+=[[e[i],e[i+1]] for i in range(len(x))]
        g=q
    if pit!=1:
        f=Fraction(1/pit).limit_denominator(60); a=resample_poly(a,f.numerator,f.denominator); g=[[x/pit,y/pit] for x,y in g]
    # trim silence
    e=np.abs(a)>.01; i0=max(0,np.argmax(e)-600); i1=min(len(a),len(a)-np.argmax(e[::-1])+1800); a=a[i0:i1]
    g=[[max(0,x-i0/SR),max(0,min(y-i0/SR,len(a)/SR))] for x,y in g]
    a=a/ (np.sqrt(np.mean(a[np.abs(a)>.02]**2))+1e-9)*.11
    if fx=='radio': a=sosfilt(butter(4,[450,2800],'band',fs=SR,output='sos'),a); a=np.tanh(a*7)*.17+np.random.default_rng(1).normal(0,.004,len(a))
    if fx=='far': a=sosfilt(butter(2,[350,3500],'band',fs=SR,output='sos'),a)*.8; b=np.zeros(len(a)+9000); b[:len(a)]=a; b[5000:5000+len(a)]+=a*.3; b[9000:]+=a*.15; a=b
    n=min(240,len(a)//4); a[:n]*=np.linspace(0,1,n); a[-n:]*=np.linspace(1,0,n)
    return np.clip(a,-.95,.95),g
import hashlib,pickle
from multiprocessing import Pool
C=D+'/cache'; os.makedirs(C,exist_ok=True)
def job(r):
    id_,who,text,gap,*o=r; o=o[0] if o else {}
    f=C+'/'+hashlib.md5(repr((text,who,o,V.get(who),4)).encode()).hexdigest()
    if not os.path.exists(f): pickle.dump(say(text,who,o),open(f,'wb'))
    return id_,pickle.load(open(f,'rb'))
with Pool(4) as pool: AUD=dict(pool.map(job,[r for r in S if r[0][0]!='#' and r[2]],chunksize=1))
t=0; T={'scenes':[],'lines':{}}; out=[]
for r in S:
    if r[0][0]=='#':
        if T['scenes']: T['scenes'][-1]['t1']=t
        T['scenes'].append({'name':r[0][1:],'t0':t}); t+=r[1]; continue
    id_,who,text,gap,*o=r; o=o[0] if o else {}
    if text:
        a,g=AUD[id_]
        hop=SR/30; env=[float(np.sqrt(np.mean(a[int(i*hop):int((i+1)*hop)]**2))) for i in range(int(len(a)/hop))]
        cap=o.get('cap',text).split()
        T['lines'][id_]={'who':who,'t0':t,'t1':t+len(a)/SR,'words':[[w,t+x,t+y] for w,(x,y) in zip(cap,g)],'env':[round(e/.2,3) for e in env]}
        out.append((t,a)); t+=len(a)/SR
    else: T['lines'][id_]={'who':who,'t0':t,'t1':t+o['dur'],'words':[],'env':[]}; t+=o['dur']
    t+=gap
T['scenes'][-1]['t1']=t; T['dur']=t
m=np.zeros(int(t*SR)+SR)
for a0,a in out: i=int(a0*SR); m[i:i+len(a)]+=a
sf.write('audio/voice.wav',m,SR); json.dump(T,open('src/timeline.json','w'))
print('duration',int(t//60),round(t%60,1))
for s_ in T['scenes']: print(s_['name'],round(s_['t0'],1),round(s_['t1']-s_['t0'],1))
