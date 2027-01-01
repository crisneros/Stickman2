"""Synthesised sound effects shared by every episode (numpy arrays, mono, 48 kHz)"""
import numpy as np
from scipy.signal import butter, sosfilt
SR=48000; rng=np.random.default_rng(3); T=lambda d: np.arange(int(d*SR))/SR
bp=lambda x,a,b,o=2: sosfilt(butter(o,[a,b],"band",fs=SR,output="sos"),x)
noise=lambda d: rng.standard_normal(int(d*SR))
def whoosh(d=.35):
    t=T(d); n=noise(d); lo=bp(n,300,1200); hi=bp(n,1500,6000); w=np.sin(np.pi*t/d)**2; return (lo*(1-t/d)+hi*t/d)*w
def thud(d=.35,f=85): t=T(d); return np.sin(2*np.pi*(f*t+25*np.exp(-t*30)/30*-6))*np.exp(-t*14)+bp(noise(d),200,1800)*np.exp(-t*60)*.6
def pop(f=420): t=T(.12); return np.sin(2*np.pi*np.cumsum(f+900*t/.12)/SR)*np.exp(-t*34)
def ding(fs=(2093,2637,3136),d=.9): t=T(d); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(5+i*1.5)) for i,f in enumerate(fs))/3
def kaching(): x=np.zeros(int(1.1*SR)); c=bp(noise(.05),2000,7000)*np.exp(-T(.05)*70); x[:len(c)]+=c; c2=c*.8; x[int(.07*SR):int(.07*SR)+len(c2)]+=c2; d=ding((2349,3520,4699),.9); x[int(.12*SR):int(.12*SR)+len(d)]+=d*.9; return x
def clink(): t=T(.4); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(16+i*6)) for i,f in enumerate((4100,6230,8900)))/3
def coinjingle():
    x=np.zeros(int(.9*SR))
    for s in (0,.14,.25,.42): c=clink()*rng.uniform(.5,1); a=int(s*SR); x[a:a+len(c)]+=c
    return x
def bell(): x=np.zeros(int(1.6*SR)); [x.__setitem__(slice(int(s*SR),int(s*SR)+int(1.1*SR)), x[int(s*SR):int(s*SR)+int(1.1*SR)]+ding((1760,2960,4435),1.1)*g) for s,g in ((0,1),(.16,.7),(.3,.45))]; return x
def boom(d=2.2): t=T(d); return np.sin(2*np.pi*(38*t+ (1-np.exp(-t*9))*5))*np.exp(-t*2)+bp(noise(d),60,500)*np.exp(-t*6)*.8
def tick(f=2600): t=T(.05); return bp(noise(.05),1500,7000)*np.exp(-t*140)+np.sin(2*np.pi*f*t)*np.exp(-t*120)*.5
def riser(d): t=T(d); f=220*2**(t/d*1.6); return (np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*1.5)/SR))*(t/d)**2+bp(noise(d),800,5000)*(t/d)**3*.5
def shimmer(): x=np.zeros(int(1.5*SR)); [x.__setitem__(slice(int(i*.05*SR),int(i*.05*SR)+int(.8*SR)), x[int(i*.05*SR):int(i*.05*SR)+int(.8*SR)]+ding((f,),.8)*.6) for i,f in enumerate((1047,1319,1568,2093,2637,3136,4186))]; return x
def scratchy(): t=T(.28); return bp(noise(.28),600,3500)*np.abs(np.sin(2*np.pi*(9*t+20*t*t)))*np.exp(-t*5)
def step(): return thud(.12,120)*.5+bp(noise(.12),400,2500)*np.exp(-T(.12)*60)*.4
