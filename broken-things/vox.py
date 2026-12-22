"""Wordless voices (scream, hmph, ahem) made from the speech model's own vowels with new pitch and length."""
import numpy as np,pyworld as pw,soundfile as sf,os,sys
from scipy.signal import butter,sosfilt
from voice import say,SR
os.makedirs('audio/.vox',exist_ok=True); bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def emote(ph,who,f0,dur,seed=0,air=.05,speed=.8,shape=1.,formant=1.,jit=.012,text='Ah.'):
    """f0: Hz along the sound; the vowel's frames are stretched to dur seconds"""
    r=np.random.default_rng(seed); a,_=say(text,who,speed,1.,'',ph); a=a.astype(np.float64); f,t=pw.harvest(a,SR,60,700); sp=pw.cheaptrick(a,f,t,SR); ap=pw.d4c(a,f,t,SR); v=np.where(f>0)[0]; i0,i1=max(0,v[0]-4),min(len(f)-1,v[-1]+3); n=int(dur/.005); u=np.linspace(0,1,n); src=i0+(i1-i0)*(u*.9+.05); k=src.astype(int)
    S=sp[k]; P=ap[k]
    if formant!=1: x=np.arange(S.shape[1]); S=np.stack([np.interp(x/formant,x,q) for q in S])
    F=np.interp(u,np.linspace(0,1,len(f0)),f0)*(1+np.convolve(r.normal(0,1,n+7),np.ones(8)/8,'valid')[:n]*jit*2.8); g=np.minimum(1,u/.06)*np.minimum(1,(1-u)/.25)**shape
    y=pw.synthesize(F,np.maximum(S*(g[:,None]**2),1e-16),np.clip(P+air,0,1),SR,5.0); return y/(np.abs(y).max()+1e-9)*.8
def mix(parts,d): 
    o=np.zeros(int(d*SR)); 
    for t,x,g in parts: i=int(t*SR); x=x[:max(0,len(o)-i)]; o[i:i+len(x)]+=x*g
    return o/np.abs(o).max()*.85
if __name__=='__main__':
    try: from ears import tagger; tg=tagger(2,5)   # optional listening check
    except Exception: tg=lambda *a:''
    K={
    'scream':lambda:np.tanh(2.2*emote('ˈɑːːː','bf_lily',[700,1150,1250,1150,900],.8,1,.12,.7,.8,1.15,.02)),'scream2':lambda:np.tanh(2.2*emote('ˈɑːːː','bf_lily',[800,1200,1150,850],.5,1,.12,.7,.8,1.15,.02)),
    'hmph':lambda:mix([(.0,bp(np.random.default_rng(1).normal(0,1,int(.09*SR)),600,3600)*np.hanning(int(.09*SR)),.35),(.05,emote('mːːːː','bf_isabella',[300,270,205],.30,3,.05,.8,1.2,text='Mm.'),1)],.5),
    'ahem':lambda:np.asarray(say('Ahem.','af_bella',1.0,1.04)[0])}
    for k in sys.argv[1:] or K: x=K[k](); sf.write(f'audio/.vox/{k}.wav',x,SR); print(k,round(len(x)/SR,2),tg(np.concatenate([np.zeros(3000),x,np.zeros(6000)]).astype(np.float32),SR))
