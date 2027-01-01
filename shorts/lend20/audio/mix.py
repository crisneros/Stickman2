import numpy as np, soundfile as sf, subprocess, os
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR=48000; D=47.75; N=int(D*SR); rng=np.random.default_rng(1)
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,'f4').astype(float)
v=load('v.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N]; v*=.5/np.percentile(abs(v),99.5)
fx=np.zeros(N)
def put(x,t,g,cut=None,a=0):
    x=x[int(a*SR):]; x=x[:int(cut*SR)].copy() if cut else x.copy(); n=min(len(x),int(.04*SR)); x[-n:]*=np.linspace(1,0,n); i=int(t*SR); x=x[:N-i]; fx[i:i+len(x)]+=x*10**(g/20)/max(1e-6,abs(x).max())
T=lambda d: np.arange(int(d*SR))/SR
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def whoosh(d=.28,a=500,b=3500): t=T(d); return bp(rng.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2
def pop(f=520,d=.09): t=T(d); return np.sin(2*np.pi*(f*t+f*2.2*t*t/d/2))*np.exp(-t*38)
def boom(f=58,d=.7): t=T(d); return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*18))))*np.exp(-t*6)+.25*bp(rng.normal(size=len(t)),80,900)*np.exp(-t*25)
def ding(f=1250,d=.35): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*11)
def boing(d=.5): t=T(d); return np.sin(2*np.pi*(190*t+26*np.sin(2*np.pi*9*t)*np.exp(-t*5)))*np.exp(-t*6)
def click(): t=T(.03); return bp(rng.normal(size=len(t)),1500,7000)*np.exp(-t*190)
def squeak(d=.16): t=T(d); return np.sin(2*np.pi*(700*t+1500*t*t))*np.sin(np.pi*t/d)
L={k:load(k+'.wav') for k in 'jet dog gavel coffin pages shine env cry'.split()}
for c in (1.90,5.70,9.87,12.02,15.22,20.42,24.74,28.99,34.74,40.24,45.80): put(whoosh(),c-.12,-24)
put(whoosh(.18,900,5000),1.1,-16); put(pop(700),1.28,-16); put(boom(70,.4),0.02,-18)
for i in range(9): put(click(),4.17+.125*i,-15)
put(L['pages'],4.15,-14,1.3); put(boom(),5.18,-11); put(boing(),5.95,-14)
put(whoosh(.2),7.5,-22); put(pop(600),7.56,-10)
for i in range(3): put(pop(330,.05),8.17+.24*i,-20)
put(ding(620,.5),9.2,-13); put(boom(50,.6),9.22,-13)
put(ding(),9.9,-12); put(ding(1650),10.02,-13); put(squeak(),10.5,-15)
put(L['jet'],10.9,-9,1.15); put(L['jet'],13.4,-25,1.8)
for i in range(6): put(boom(110,.1),15.3+.21*i,-19)
put(L['shine'],16.6,-10,1.15); put(L['dog'],18.0,-10,.7); put(L['shine'],17.8,-20,.8)
put(whoosh(.3,300,1500),18.95,-20); put(squeak(),20.9,-20)
put(whoosh(.2),21.55,-18); put(boom(60,.4),22.37,-15); put(click(),24.21,-5); put(ding(900,.6),24.22,-14); put(click(),24.3,-10)
put(L['gavel'],25.0,-13,.9); put(whoosh(.2),25.08,-17); put(whoosh(.5,300,1800),29.6,-19); put(L['gavel'],31.55,-5,.75)
for i in range(7): put(click(),[31.98,32.28,32.48,32.68,32.88,33.08,33.28][i],-10)
put(whoosh(1.3,300,4000),31.98,-15); put(boom(50,.6),33.3,-13)
put(ding(440,1.1),34.85,-14); put(ding(440,1.1),35.5,-16); put(L['shine'],39.2,-16,1.0)
put(L['cry'],40.3,-11,1.05); put(L['env'],41.5,-14,.9,1.0); put(pop(480),42.42,-12); put(boom(45,.8),42.72,-7)
put(L['coffin'],43.5,-9,.9,1.9); put(boom(52,.9),44.08,-5); put(whoosh(.25),44.7,-15); put(boing(),44.85,-13); put(pop(800),46.3,-14); put(ding(1700,.5),47.08,-12)
m=load('music.mp3')[:N]; m=m/np.percentile(abs(m),99.5)
e=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same')); duck=1-.45*np.clip(e/.12,0,1)
g=np.ones(N); 
for a,b,q in ((31.95,34.7,.8),(34.7,42.45,.55),(42.5,44.05,.0),(44.05,45.8,.5)): g[int(a*SR):int(b*SR)]=q
g=np.convolve(np.pad(g,2400,'edge'),np.ones(4801)/4801,'valid')[:N]
y=v+.62*fx+m*.11*duck*g; y[-int(.08*SR):]*=np.linspace(1,0,int(.08*SR)); y/=max(1,abs(y).max()/.98)
sf.write('mix.wav',y,SR)
