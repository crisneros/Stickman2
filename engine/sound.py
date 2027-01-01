"""Synth effects + mixer. from sound import *; M=Mix(__file__, seconds); M.put(pop(), t, db); M.finish(musicdips=[(a,b,gain)])"""
import numpy as np, soundfile as sf, subprocess, os, json, re
from scipy.signal import butter, sosfilt
SR=48000; rng=np.random.default_rng(1)
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,'f4').astype(float)
T=lambda d: np.arange(int(d*SR))/SR
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def whoosh(d=.28,a=500,b=3500): t=T(d); return bp(rng.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2
def pop(f=520,d=.09): t=T(d); return np.sin(2*np.pi*(f*t+f*2.2*t*t/d/2))*np.exp(-t*38)
def boom(f=58,d=.7): t=T(d); return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*18))))*np.exp(-t*6)+.25*bp(rng.normal(size=len(t)),80,900)*np.exp(-t*25)
def ding(f=1250,d=.35): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*11)
def boing(d=.5): t=T(d); return np.sin(2*np.pi*(190*t+26*np.sin(2*np.pi*9*t)*np.exp(-t*5)))*np.exp(-t*6)
def click(): t=T(.03); return bp(rng.normal(size=len(t)),1500,7000)*np.exp(-t*190)
def squeak(d=.16): t=T(d); return np.sin(2*np.pi*(700*t+1500*t*t))*np.sin(np.pi*t/d)

class Mix:
    def __init__(s,f,D):
        os.chdir(os.path.dirname(os.path.abspath(f))); s.N=N=int(D*SR); v=load('v.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N]; s.v=v*.5/np.percentile(abs(v),99.5); s.fx=np.zeros(N)
    def put(s,x,t,g,cut=None,a=0):
        x=x[int(a*SR):]; x=(x[:int(cut*SR)] if cut else x).copy(); n=min(len(x),int(.04*SR)); x[-n:]*=np.linspace(1,0,n); i=int(t*SR); x=x[:s.N-i]; s.fx[i:i+len(x)]+=x*10**(g/20)/max(1e-6,abs(x).max())
    def finish(s,dips=(),out='master.wav'):
        N=s.N; m=load('music.mp3'); m=np.tile(m,1+N//len(m))[:N]; m=m/np.percentile(abs(m),99.5)
        e=np.sqrt(np.convolve(s.v**2,np.ones(4800)/4800,'same')); g=np.ones(N)
        for a,b,q in dips: g[int(a*SR):int(b*SR)]=q
        g=np.convolve(np.pad(g,2400,'edge'),np.ones(4801)/4801,'valid')[:N]
        y=s.v+.62*s.fx+m*.11*(1-.45*np.clip(e/.12,0,1))*g; n=int(.08*SR); y[-n:]*=np.linspace(1,0,n); y/=max(1,abs(y).max()/.98); sf.write('mix.wav',y,SR)
        r=subprocess.run('ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json -f null -'.split(),capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
        af='loudnorm=I=-14:TP=-1.5:LRA=9:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true'%tuple(j[k] for k in ('input_i','input_tp','input_lra','input_thresh','target_offset'))
        subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',af,'-ar','48000',out],check=True); os.remove('mix.wav'); print('mastered, input',j['input_i'],'LUFS')
