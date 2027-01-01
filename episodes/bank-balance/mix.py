"""Synthesised SFX + music + ambience under the narration -> out/mix.wav (run from repo root)"""
import json, re, subprocess, numpy as np, soundfile as sf
SR=48000; V=json.load(open("audio/voice.json"))
k=lambda s: re.sub(r"[^a-z']","",s.lower())
def at(ph,n=1):
    p=[k(w) for w in ph.split()]; W=V["words"]
    for i in range(len(W)-len(p)+1):
        if all(k(W[i+j]["w"])==p[j] for j in range(len(p))):
            n-=1
            if n==0: return W[i]["s"]
    raise SystemExit("no phrase "+ph)
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
END=V["duration"]+1.85; N=int(END*SR)
import sys; sys.path.insert(0,'engine'); from sfx import *
from scipy.ndimage import uniform_filter1d as smooth
fx=np.zeros((N,2))
def put(x,t,db,pan=0):
    x=x/np.abs(x).max()*10**(db/20); a=max(0,int(t*SR)); b=min(N,a+len(x))
    fx[a:b]+=np.stack([x*min(1,1-pan),x*min(1,1+pan)],1)[:b-a]
ev=[(whoosh(.3),at("shoves")-.1,-20,.3),(thud(),at("shoves")+.12,-13),(pop(),at("number"),-17),(thud(.5,60),at("Minus four hundred")+1.1,-17),(pop(900),at("You blink")+.2,-25),(pop(900),at("You blink")+.48,-25),(pop(),at("It's still there"),-22),
 (kaching(),at("Twelve"),-20),(pop(600),at("free cookie")+.1,-17),(whoosh(.25),at("Look closer"),-20),(whoosh(.3),at("The watch is")-.15,-22),(bell(),at("door"),-19,-.3),(whoosh(.2),at("Two different"),-27),(coinjingle(),at("He counts"),-22),
 (pop(500),at("You look up")+.15,-22),(riser(at("dollars",3)-at("Eighty")),at("Eighty"),-25),(kaching(),at("dollars",3)+.1,-13),(boom(1.4),at("dollars",3)+.1,-15),(thud(.3,70),at("says minus"),-17),
 (clink(),at("on the counter")+.08,-15),(shimmer(),at("on the counter")+.15,-27),(pop(1000),at("looks above"),-22),(pop(),at("Three dollars"),-17),(ding(),at("eighteen")+.3,-25),(scratchy(),at("Wait")-.05,-19),(thud(.4,70),at("He can see"),-16),
 (whoosh(.6),at("He leans in"),-25),(pop(700),at("obviously")+.15,-25),(whoosh(.25),at("you look",2),-21),(boom(1.6),at("She doesn't have"),-19),(boom(2.3),at("countdown")+.05,-10),(boom(1.5),END-.55,-12)]
for c in ("The watch is","The car outside","And the suit"): ev.append((pop(500),at(c)-.05,-21))
for c in ("rented","leased","The tag is"): ev.append((thud(.25,100),at(c)+.16,-15))
for i,w in enumerate(("everyone's","bank","balance")): ev.append((pop(450+150*i),at("everyone's")+i*.16+.03,-20))
s=at("An old man")
while s<at("Torn"): ev.append((step(),s,-25,-.2)); s+=.34
s=at("Three dollars")
while s<at("Three dollars")+1.0: ev.append((tick(3000),s,-31)); s+=.07
s=at("Eighty")
while s<at("dollars",3): ev.append((tick(3400),s,-29)); s+=.055
s=at("countdown")+.05
while s<END-.6: ev.append((tick(2000),s,-15)); s+=.5
for e in ev: put(*e)
vo=load("audio/voice.wav"); voice=np.zeros((N,2)); voice[:len(vo)]=vo; voice*=10**(-17/20)/np.sqrt((voice**2).mean()); voice=np.tanh(voice*1.1)*.82
mu=load("audio/music.mp3"); rms=lambda x: np.sqrt((x**2).mean())
# music follows the story: playful part up to the whisper, its tense tail after it, silence on "Wait"
t1,t2,tail=at("Wait")-.05,at("He leans in"),len(mu)/SR-16.5
m=np.zeros((N,2)); a=int(t1*SR); m[:a]=mu[:a]; b=int(t2*SR); seg=mu[int(tail*SR):int(tail*SR)+N-b]; m[b:b+len(seg)]=seg/max(rms(seg),1e-4)*rms(mu[:a])
def fade(x,i,j,up): r=np.linspace(0,1,j-i)[:,None]; x[i:j]*=r if up else 1-r
fade(m,a-int(.06*SR),a,False); fade(m,b,b+int(.5*SR),True); q=int((END-.5)*SR); m[q:]=0; fade(m,q-int(.05*SR),q,False)
env=np.repeat(np.array(V["env"]),SR//30)[:N]; env=np.pad(env,(0,N-len(env))); w=SR//4; env=smooth(np.minimum(1,env*1.6),w)
m*=(10**(-15/20)*rms(voice)/rms(mu[:a]))*(1-.42*env)[:,None]
cf=load("audio/cafe.mp3"); cf=np.tile(cf,(4,1))[:N]; cf*=10**(-24/20)*rms(voice)/rms(cf); cf[b:]*=.35; cf[q:]=0
mix=voice+m+cf+fx; mix=np.tanh(mix*.8)/.8
sf.write("out/mix_raw.wav",mix,SR,subtype="FLOAT")
j=json.loads(re.search(r"\{[^{}]*\}\s*$",subprocess.run(["ffmpeg","-i","out/mix_raw.wav","-af","loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr).group())
subprocess.run(["ffmpeg","-v","error","-y","-i","out/mix_raw.wav","-af",f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true","-ar","48000","out/mix.wav"],check=True)
print("duration",END,"voice/music dB gap",round(20*np.log10(rms(voice[:a])/rms(m[:a])),1),"raw LUFS",j["input_i"])
