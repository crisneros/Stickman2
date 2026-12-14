import json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample
SR=24000; rng=np.random.default_rng(7)
lines=json.load(open('lines.json'))
gaps=[.15,.5,.3,None,.2,.15,None,.35,.3,.25,.4,.4,.35,.6,.5,.3,.3]
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def reverb(x,dec=1.6,mix=.35):
    n=int(dec*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/dec); ir=lp(ir,3500); ir/=np.sqrt((ir**2).sum())
    w=np.convolve(x,ir)[:len(x)+n]; w=np.pad(w,(0,len(x)+n-len(w))); d=np.concatenate([x,np.zeros(n)]); return (1-mix)*d+mix*w*0.6
def hum(notes, dur, detune=0, vib=5.0, gap=.04):
    out=[]
    for f in notes:
        f=f*2**(detune/1200); n=int(dur*SR); t=np.arange(n)/SR
        ph=2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*vib*t)))/SR
        s=sum((1/h**1.3)*np.sin(h*ph) for h in range(1,9))
        s=lp(s,900,2)+.15*lp(s,2200)
        env=np.minimum(1,t/.07)*np.minimum(1,(dur-t)/.12).clip(0)
        out.append(s*env); out.append(np.zeros(int(gap*SR)))
    y=np.concatenate(out); return y/np.abs(y).max()
N={'C5':523.25,'A4':440.0,'G4':392.0,'F4':349.23,'Bb4':466.16}
MEL=['C5','A4','Bb4','G4','F4']
tl=[]; t=0; events={}
voice=[]
for i,l in enumerate(lines):
    a,_=sf.read(f'audio/l{i:02d}.wav')
    if i==12:  # whisper: pitch down + slow, breathy noise, reverb
        a=resample(a,int(len(a)*1.18)); a=a/np.abs(a).max()
        env=lp(np.abs(a),30); a=.55*hp(a,250)+ .45*hp(rng.standard_normal(len(a))*env*1.8,1500)
        dl=len(a); a=reverb(a,2.2,.45)*0.9; a=a[:dl+int(.9*SR)]; a[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
    if gaps[i] is None:
        if i==3: t+= .2; events['hum5']=t; t+=5*.42+.3
        if i==6: t+= .2; events['hum4a']=t; t+=4*.62+.9
    else: t+=gaps[i]
    tl.append({'i':i,'start':round(t,3),'end':round(t+len(a)/SR,3),'text':l['tts']}); voice.append((t,a)); t+=len(a)/SR
    if i==15: t+=.15; events['hum4b']=t; t+=4*.55+.15
T=t+.6; L=int(T*SR); mixv=np.zeros(L+SR*3); fx=np.zeros_like(mixv)
for s,a in voice: n=int(s*SR); mixv[n:n+len(a)]+=a
def add(buf,s,a,g): n=int(s*SR); buf[n:n+len(a)]+=a[:len(buf)-n]*10**(g/20)
add(fx,events['hum5'],reverb(hum([N[m] for m in MEL],.42),1.2,.25),-9)
add(fx,events['hum4a'],reverb(hum([N[m]*.97 for m in MEL[:4]],.62,detune=-35,vib=3),2.5,.5),-8)
add(fx,events['hum4b'],reverb(hum([N[m]*.97 for m in MEL[:4]],.55,detune=-35,vib=3),2.5,.5),-7)
# drone bed
tt=np.arange(len(fx))/SR
drone=sum(np.sin(2*np.pi*f*tt+p) for f,p in [(55,0),(55.7,1),(82.4,2),(116.5,.5)])*.25
drone+=lp(rng.standard_normal(len(tt)),300)*.6
drone*=(.7+.3*np.sin(2*np.pi*.11*tt))
# swell toward whisper, duck after the end
sw=np.interp(tt,[0,events['hum4a'],tl[12]["start"],tl[12]['start']+.3,tl[13]['start'],T,T+3],[.5,.7,1.4,.4,.8,1.1,0])
fx+=drone/np.abs(drone).max()*sw*10**(-27/20)
# phone buzz
b=tl[8]['start']+.55; bz=np.concatenate([np.sin(2*np.pi*170*np.arange(int(.18*SR))/SR)*np.sign(np.sin(2*np.pi*28*np.arange(int(.18*SR))/SR)),np.zeros(int(.12*SR))]*2)
add(fx,b,lp(bz,1200),-17)
# sting at whisper
st=tl[12]['start']-.05; n=int(2.5*SR); x=np.arange(n)/SR
sting=sum(np.sin(2*np.pi*f*x) for f in [92.5,98,138.6,185,196])*np.exp(-x*1.6)+lp(rng.standard_normal(n),900)*np.exp(-x*4)*2
add(fx,st,reverb(sting/np.abs(sting).max(),2,.4),-13)
# heartbeat under blanket
for k in range(4):
    for d,g in [(0,0),(.22,-4)]:
        n=int(.25*SR); x=np.arange(n)/SR; th=np.sin(2*np.pi*55*x)*np.exp(-x*22)
        add(fx,tl[13]['start']+.1+k*.72+d,th,-15+g)
# door creak at mom opens
cs=tl[15]['start']; n=int(1.3*SR); x=np.arange(n)/SR
fr=220+90*np.sin(2*np.pi*.9*x)+40*rng.standard_normal(n).cumsum()/SR*3
cr=np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*(rng.random(n)>.3)
cr=hp(lp(cr,2500),400)*np.minimum(1,x/.1)*np.minimum(1,(1.3-x)/.3)
add(fx,cs,cr,-25)
# whoosh at first scene change
mix=mixv+fx; mix=mix[:int((T+.4)*SR)]
fade=np.ones(len(mix)); fade[-int(.3*SR):]=np.linspace(1,0,int(.3*SR)); mix*=fade
mix=mix/np.abs(mix).max()*.89
sf.write('audio/mix.wav',mix,SR); sf.write('audio/voice.wav',mixv[:len(mix)],SR)
json.dump({'lines':tl,'events':events,'dur':len(mix)/SR},open('timeline.json','w'),indent=1)
print(round(len(mix)/SR,2), events)
