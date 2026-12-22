"""Kokoro speech with exact word times, voice blending, and a small effects chain (child, elderly, telephone)."""
import onnx,onnxruntime as ort,numpy as np,os
from scipy.signal import resample_poly,butter,sosfilt
from fractions import Fraction
from kokoro_onnx.tokenizer import Tokenizer
D=os.environ.get('KOKORO_DIR','models'); SR=24000
_s=None
def _load():
    global _s,_vo,_tk
    if _s: return
    P=D+'/k_dur.onnx'
    if not os.path.exists(P):
        m=onnx.load(D+'/k.onnx'); m.graph.output.append(onnx.helper.make_empty_tensor_value_info('/encoder/Clip_output_0')); onnx.save(m,P)
    so=ort.SessionOptions(); so.intra_op_num_threads=1; _s=ort.InferenceSession(P,so); _vo=np.load(D+'/voices.bin'); _tk=Tokenizer()
def style(mix,n):  # "am_michael*.6+bm_george*.4"
    r=0;w=0
    for p in mix.split('+'):
        v,*k=p.split('*'); k=float(k[0]) if k else 1; r=r+_vo[v][n]*k; w+=k
    return (r/w).astype(np.float32)
bpf=lambda a,lo,hi,o=4: sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),a)
def wobble(a,depth,rate,seed=0):  # slow pitch tremor by time-varying resampling; keeps length
    n=len(a);t=np.arange(n)/SR;rng=np.random.default_rng(seed);j=np.interp(t,np.linspace(0,t[-1],max(4,int(t[-1]*3))),rng.normal(0,1,max(4,int(t[-1]*3))))
    sp=1+depth*np.sin(2*np.pi*rate*t+j*.8); p=np.cumsum(sp);p=(p-p[0])*(n-1)/(p[-1]-p[0]); return np.interp(p,np.arange(n),a)
def say(text,mix,speed=1.,pitch=1.,fx='',ph=None,crop=None):
    """returns audio, [[start,end] per word]"""
    if crop:   # speak a longer sentence, keep it from word n on (single words sound more natural that way)
        a,g=say(crop[0],mix,speed,pitch,fx,ph); n=crop[1]; i=int(max(0,(g[n][0]-.03))*SR); a=a[i:].copy(); a[:240]*=np.linspace(0,1,240); return a,[[max(0,x-i/SR),y-i/SR] for x,y in g[n:]]
    _load(); words=text.split(); lang='en-gb' if mix[0]=='b' else 'en-us'; ph=ph or _tk.phonemize(text,lang)
    ids=_tk.tokenize(ph); a,d=_s.run(['audio','/encoder/Clip_output_0'],{'tokens':[[0,*ids,0]],'style':style(mix,len(ids)),'speed':np.array([speed/pitch],np.float32)})
    a=a.squeeze(); d=d.squeeze(); t=np.concatenate([[0],np.cumsum(d)]); t=t/t[-1]*len(a)/SR
    keep=[c for c in ph if c in _tk.vocab]; g=[];cur=None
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
            L=np.cumsum([0]+[len(words[i])+1 for i in x]); L=L/L[-1]; e=g[y[0]][0]+L*(g[y[-1]][1]-g[y[0]][0]); q+=[[e[i],e[i+1]] for i in range(len(x))]
        g=q
    if pitch!=1:
        f=Fraction(1/pitch).limit_denominator(60); a=resample_poly(a,f.numerator,f.denominator); g=[[x/pitch,y/pitch] for x,y in g]
    e=np.abs(a)>.01; i0=max(0,np.argmax(e)-600); i1=min(len(a),len(a)-np.argmax(e[::-1])+1800); a=a[i0:i1]
    g=[[max(0,x-i0/SR),max(0,min(y-i0/SR,len(a)/SR))] for x,y in g]
    if 'old' in fx: a=wobble(a,.011,5.2,len(text)); n=len(a); a=a*(1+.10*np.sin(2*np.pi*5.2*np.arange(n)/SR+1)); a=a+sosfilt(butter(2,[1500,5000],'band',fs=SR,output='sos'),np.random.default_rng(2).normal(0,1,n))*np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'))*.10
    a=a/(np.sqrt(np.mean(a[np.abs(a)>.02]**2))+1e-9)*.11
    if 'phone' in fx:   # answering machine tape: narrow band, hiss, flutter
        a=wobble(a,.004,7.5,5); a=bpf(a,380,3100); a=np.tanh(a*6)*.16; a=a+bpf(np.random.default_rng(1).normal(0,1,len(a)),500,3400,2)*.006
    n=min(240,len(a)//4); a[:n]*=np.linspace(0,1,n); a[-n:]*=np.linspace(1,0,n)
    return np.clip(a,-.95,.95),g
