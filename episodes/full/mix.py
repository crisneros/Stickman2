"""Soundtrack for the full episode -> out/mix_full.wav (run from the repo root, after assemble.py)"""
import json, re, subprocess, sys, numpy as np, soundfile as sf
sys.path.insert(0,"engine"); from sfx import *
from scipy.ndimage import uniform_filter1d as smooth
EP="episodes/full"; V=json.load(open(f"{EP}/voice.json")); W=V["words"]; END=V["duration"]+2.5; N=int(END*SR); CUT=END-.6
k=lambda s: re.sub(r"[^a-z']","",s.lower()); KW=[k(w["w"]) for w in W]
def find(ph,i=0,n=1):
    p=[k(w) for w in ph.split()]
    for j in range(i,len(W)):
        if KW[j:j+len(p)]==p:
            n-=1
            if n==0: return j
    raise SystemExit("no phrase "+ph)
first=lambda ph,n=1: W[find(ph,0,n)]["s"]
cur=next(i for i,w in enumerate(W) if w["p"]==1)
def at(ph):                       # cues after the opening are listed in story order
    global cur; cur=find(ph,cur); return W[cur]["s"]
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x: np.sqrt((x**2).mean())
fx=np.zeros((N,2))
def put(x,t,db,pan=0):
    x=x/np.abs(x).max()*10**(db/20); a=max(0,int(t*SR)); b=min(N,a+len(x))
    if b>a: fx[a:b]+=np.stack([x*min(1,1-pan),x*min(1,1+pan)],1)[:b-a]
# ---------- extra effects
def alarm(d=.5): t=T(d); return np.sin(2*np.pi*880*t)*(np.sin(2*np.pi*6*t)>0)*np.exp(-t*2)
def buzz(d=.5): t=T(d); return np.sign(np.sin(2*np.pi*130*t))*.5*np.minimum(1,(d-t)*20)+np.sign(np.sin(2*np.pi*97*t))*.4*np.minimum(1,(d-t)*20)
def beep(f=980,d=.09): t=T(d); return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t,d-t)*200)
def powerdown(d=.9): t=T(d); return np.sin(2*np.pi*np.cumsum(420*np.exp(-t*3.2)+35)/SR)*np.exp(-t*1.5)+bp(noise(d),3000,7000)*np.exp(-t*6)*.5
def spring_(d=.7): t=T(d); return np.sin(2*np.pi*np.cumsum(260+150*np.sin(2*np.pi*11*t)*np.exp(-t*4))/SR)*np.exp(-t*5)
def fanfare():
    x=np.zeros(int(1.5*SR))
    for s,f in ((0,523),(.13,659),(.26,784),(.39,1047)):
        t=T(1.0 if f==1047 else .3); y=sum(np.sin(2*np.pi*f*h*t)/h for h in (1,2,3,4))*np.exp(-t*(2.5 if f==1047 else 6)); a=int(s*SR); x[a:a+len(y)]+=y
    return x
# ---------- opening (same as the demo)
f=first; d3=f("dollars",3)
E=[(whoosh(.3),f("shoves")-.1,-20,.3),(thud(),f("shoves")+.12,-13),(pop(),f("number"),-17),(thud(.5,60),f("Minus four hundred")+1.1,-17),(pop(900),f("You blink")+.2,-25),(pop(900),f("You blink")+.48,-25),(pop(),f("It's still there"),-22),
 (kaching(),f("Twelve"),-20),(pop(600),f("free cookie")+.1,-17),(whoosh(.25),f("Look closer"),-20),(whoosh(.3),f("The watch is")-.15,-22),(bell(),f("door"),-19,-.3),(whoosh(.2),f("Two different"),-27),(coinjingle(),f("He counts"),-22),
 (pop(500),f("You look up")+.15,-22),(riser(d3-f("Eighty")),f("Eighty"),-25),(kaching(),d3+.1,-13),(boom(1.4),d3+.1,-15),(thud(.3,70),f("says minus"),-17),(clink(),f("on the counter")+.08,-15),(shimmer(),f("on the counter")+.15,-27),(pop(1000),f("looks above"),-22),
 (pop(),f("Three dollars"),-17),(ding(),f("eighteen")+.3,-25),(scratchy(),f("Wait")-.05,-19),(thud(.4,70),f("He can see"),-16),(whoosh(.6),f("He leans in"),-25),(pop(700),f("obviously")+.15,-25),(whoosh(.25),f("you look",2),-21),(boom(1.6),f("She doesn't have"),-19),(boom(2.3),f("countdown")+.05,-10)]
for c in ("The watch is","The car outside","And the suit"): E.append((pop(500),f(c)-.05,-21))
for c in ("rented","leased","The tag is"): E.append((thud(.25,100),f(c)+.16,-15))
for i in range(3): E.append((pop(450+150*i),f("everyone's")+i*.16+.03,-20))
def ticks(a,b,gap,db,fq=2000):
    while a<b: E.append((tick(fq),a,db)); a+=gap
def steps(a,b,gap=.17,db=-24):
    while a<b: E.append((step(),a,db)); a+=gap
steps(f("An old man"),f("Torn"),.34,-25); ticks(f("Three dollars"),f("Three dollars")+1,.07,-31,3000); ticks(f("Eighty"),d3,.055,-29,3400)
P0=W[cur]["s"]; ticks(f("countdown")+.05,P0-.5,.5,-15)
M=[(0,f("Wait")-.05,"A",0),(f("He leans in"),P0-.6,"C",0)]   # music: from, to, mood, dB
# ---------- the rest, in story order: e(cue, sound, dB, offset)
def e(c,*s,off=0):
    t=at(c)+off; [E.append((x,t+(r[0] if r else 0),db)) for x,db,*r in s]; return t
e("A countdown to what",(whoosh(.3),-22)); e("The old man puts",(coinjingle(),-17,.7)); e("His name is Walter",(pop(),-19)); m1=e("One hour later",(boom(1.5),-19)); ticks(m1,m1+1.5,.06,-29,2600)
M.append((P0,at("You look around")-.05,"C",-2)); mA=W[cur]["s"]
e("The barista had",(pop(),-20)); e("eleven",(clink(),-17)); e("The kid had",(pop(),-20)); e("seventy four",(clink(),-17)); e("And you",(pop(),-19)); e("seventeen",(clink(),-16)); e("Hey",(thud(.3,90),-16)); e("Somebody just took",(whoosh(.3),-22),(coinjingle(),-20,.8),(thud(),-20,1.15))
e("But do the math",(whoosh(.3),-22)); e("One penny",(pop(500),-18)); e("four million",(pop(700),-18)); e("forty thousand",(kaching(),-15)); e("In one second",(thud(.3,80),-14,.2))
M.append((mA,at("So what happens")-.1,"A",0)); mC=W[cur]["s"]
e("And she takes the rest",(whoosh(.5),-20),(powerdown(1.2),-20,.3)); e("The woman stands",(scratchy(),-26)); b=at("On her way out"); steps(b,at("bumps"),.33,-25); e("bumps",(thud(.25,100),-15,.1)); e("Just a little bump",(whoosh(.25),-22),(pop(1100),-24,.3))
e("But you look up",(pop(900),-24,.15)); e("becomes",(ding(),-18,.7)); ticks(W[cur]["s"],W[cur]["s"]+.7,.06,-28,3200)
c=e("Look closer",(whoosh(.25),-19)); M.append((mC,c-.05,"C",0)); e("This morning he had",(pop(500),-20,.5)); e("Now the badge",(thud(.3,70),-16)); e("And that badge",(whoosh(.3),-22)); e("vault",(scratchy(),-22),(thud(.5,55),-19,.3)); e("biggest",(pop(),-19))
r=at("You run"); steps(r,at("Walter has"),.16,-23); w=W[cur]["s"]; steps(w,at("Wait for me"),.33,-23); e("The bank is right",(whoosh(.6),-22)); g=e("And you stop",(scratchy(),-16)); M.append((c+.3,g,"A",1)); e("The light is red",(beep(700,.12),-22),(ding((1200,1800),.5),-24,.15)); l=W[cur]["s"]
b=e("You burst into",(thud(.5,70),-13),(whoosh(.3),-20)); steps(b,b+.9,.16,-24); M.append((b,at("He laughs so hard")-.05,"A",0)); t=at("hat"); E+= [(spring_(),t,-18),(thud(.2,140),t+.65,-20)]
w=e("Then Walter walks",(bell(),-20)); steps(w,w+1.7,.45,-24); M.append((w,at("And the whole bank")-.05,"B",-1)); g=W[cur]["s"]; [E.append((pop(450+i*120),g+.3+i*.13,-20)) for i in range(3)]
e("The guard picks up",(spring_(.9),-24,1.0)); e("Only half",(kaching(),-20,.5)); M.append((g,at("You run down")-.1,"A",-1)); r=W[cur]["s"]; steps(r,r+1.3,.16,-22)
e("The door is wide",(boom(1.8),-18)); e("And inside nothing",(shimmer(),-25)); g=e("And then you get",(ding(),-18,.38)); e("steals paper",(thud(.2,110),-17,0),(thud(.2,110),-17,.2)); e("She came for the",(whoosh(1.1),-19)); z=e("And it says five",(alarm(.6),-20),(boom(1.6),-16)); ticks(z,z+2.4,1,-19)
M.append((r,at("You read the code"),"C",1)); cur=find("The manager pulls",find("And it says five")); e("The manager pulls",(scratchy(),-24,.45),(pop(300),-17,.62)); e("He pulls another",(pop(300),-17,.58)); e("The coffee machine",(powerdown(1.1),-14)); e("Not the coffee",(thud(.3,80),-17)); c=e("You read the code",(beep(1200,.05),-26))
ticks(c,c+1.9,.11,-27,1800); o=at("It opens every"); [E.append((pop(500+40*i),o+.9+.62*i,-22)) for i in range(4)]; t=e("It counts",(beep(900),-24),(beep(1100),-24,.13),(beep(1300),-24,.26)); e("It takes",(coinjingle(),-17,.4)); e("Then it opens the next",(whoosh(.3),-23,.1)); e("Four million accounts",(riser(1.6),-22)); e("But she made one",(ding(),-20)); e("Her program thinks",(pop(),-20,.1)); M.append((c,at("It crashes")-.05,"A",-1))
g=e("It crashes",(buzz(.6),-15),(boom(1.5),-15),(powerdown(),-20,.5)); e("Everybody looks at the guard",(whoosh(.25),-22,.15)); e("I have savings",(pop(),-19)); e("So everybody looks",(whoosh(.25),-22,.15)); e("Three dollars and seventeen",(pop(),-17)); e("You have never been",(shimmer(),-24,1.5)); M.append((g+.9,at("You run to the")-.05,"A",-2)); r=W[cur]["s"]; steps(r,r+1.15,.16,-22)
c=e("Two minutes left",(alarm(.5),-21)); q=at("You ask for three"); [E.append((beep(x),q+.25*i,-21)) for i,x in enumerate((1000,800,1200,1200))]; e("minimum",(buzz(.55),-14)); e("No",(thud(.3,70),-16)); q=at("You press every"); [E.append((beep(rng.integers(6,15)*100,.05),q+i/14,-23)) for i in range(20)]
M.append((r,at("And then you see"),"C",0)); n=W[cur]["s"]; e("Balance check",(beep(1000),-20)); e("Fee",(kaching(),-15)); y=e("Yes",(fanfare(),-17)); M.append((y,at("Thirty seconds left")-.05,"A",0)); cur=find("Take my money",find("And then you see")); e("Take my money",(kaching(),-16,.1)); e("becomes",(ding(),-19,.6)); ticks(W[cur]["s"],W[cur]["s"]+.6,.06,-28,3200)
h=e("Thirty seconds left",(alarm(.6),-18),(boom(1.5),-16)); e("She had twelve",(shimmer(),-26)); e("So you send her",(beep(800),-23,.4),(beep(900),-23,.78)); e("Seventeen cents",(pop(700),-18,.6)); x=at("Ten seconds"); z=at("And the clock stops"); ticks(h+1,x,1,-22); ticks(x,z,.5,-17); e("And the clock stops")
M.append((h,z-.05,"C",2)); cur=find("Three Two",find("Ten seconds")); E+=[(boom(1.2),W[cur]["s"],-15),(boom(1.2),W[cur+1]["s"],-13)]; E.append((riser(z-x),x,-27)); s=at("stops"); E+=[(thud(.6,55),s,-9),(ding((880,1320),1.6),s+.05,-22)]
p=e("You are now officially",(fanfare(),-15),(shimmer(),-22)); e("And everybody is",(spring_(),-22,.1)); e("error",(buzz(.5),-16)); e("Her clock is gone",(powerdown(.8),-20,.3)); e("guard",(whoosh(.3),-20,-.25),(thud(.3,80),-15,.05)); e("He found his hat",(pop(),-20,.2),(ding(),-20,.3)); t=e("Minus four hundred",(powerdown(1.1),-16)); ticks(t,t+1.1,.06,-27,2800); e("due",(thud(.3,70),-13,.15))
v=at("That evening"); M.append((p,v-.1,"A",0)); e("you never know who",*[(pop(480+40*i),-25,i*.06) for i in range(9)]); e("So every day",(coinjingle(),-22)); ticks(at("Eleven years"),W[cur]["s"]+1.6,.05,-32,1700); e("He puts a coin",(clink(),-16,1.0)); e("It's your dime",(shimmer(),-22)); o=at("One"); M.append((v,o-.15,"B",1))
w=e("Three weeks later",(bell(),-22)); e("owns",(fanfare(),-21)); e("two",(pop(),-20)); e("He counts his",(coinjingle(),-20)); e("You both laugh"); M.append((w,at("Then he looks")+.4,"A",0)); q=e("And he stops",(boom(1.8),-19)); e("What",(pop(400),-26)); e("You turn to",(whoosh(.6),-26)); u=at("You have a countdown"); M.append((q,u-.05,"C",-2)); c=at("countdown"); E+=[(boom(2.3),c+.03,-9),(boom(1.5),CUT,-12)]; ticks(c+.5,CUT-.05,.5,-14)
for x in E: put(*x)
# ---------- voice, looped music, room tone
vo=load(f"{EP}/voice.wav"); voice=np.zeros((N,2)); voice[:len(vo)]=vo[:N]; voice*=10**(-17/20)/rms(voice); voice=np.tanh(voice*1.1)*.82
mu=load("audio/music.mp3"); mono=mu.mean(1); hop=480
fl=np.diff(np.log1p(50*np.sqrt(np.add.reduceat(mono[:len(mono)//hop*hop]**2,np.arange(0,len(mono)//hop*hop,hop))))).clip(0); fl-=fl.mean()
ac=np.correlate(fl,fl,"full")[len(fl)-1:]; lag=np.arange(33,86); beat=(33+np.argmax([ac[l]+.5*ac[2*l]+.25*ac[4*l] for l in lag]))*hop/SR; bar=4*beat
MOOD={"A":(.5,34),"B":(36,59),"C":(len(mu)/SR-16.5,len(mu)/SR-1.2)}; X=.25
def bed(m,d):                     # whole bars only, short crossfades, so the loop stays on the beat
    a,b=MOOD[m]; L=int(int((b-a-X)/bar)*bar*SR); x=int(X*SR); s=mu[int(a*SR):int(a*SR)+L+x].copy(); s*=.05/rms(s); r=np.sin(np.linspace(0,np.pi/2,x))[:,None]; out=np.zeros((int(d*SR)+L+x,2)); p=0
    while p<d*SR:
        y=s.copy()
        if p: y[:x]*=r
        y[-x:]*=r[::-1]; out[p:p+len(y)]+=y; p+=L
    return out[:int(d*SR)]
m=np.zeros((N,2)); M.sort()
for a,b,mood,db in M:
    assert b>a,(a,b,mood); y=bed(mood,b-a)*10**(db/20); i,o=int(.12*SR),int(.06*SR); y[:i]*=np.linspace(0,1,i)[:,None]; y[-o:]*=np.linspace(1,0,o)[:,None]; s=int(a*SR); m[s:s+len(y)]+=y[:N-s]
env=np.repeat(np.array(V["env"]),SR//30)[:N]; env=np.pad(env,(0,N-len(env))); w=SR//4; env=smooth(np.minimum(1,env*1.6),w)
m*=(10**(-15/20)*rms(voice)/.05)*(1-.42*env)[:,None]
cf=load("audio/cafe.mp3"); cf=np.tile(cf,(int(N/len(cf))+1,1))[:N]; cf*=10**(-24/20)*rms(voice)/rms(cf); g=np.full(N,.12); g[:int(f("He leans in")*SR)]=1
for a,b,v in ((P0,first("You run"),.7),(first("And gold watch guy"),first("That evening"),.8),(first("Three weeks later"),first("And he stops"),.9)): g[int(a*SR):int(b*SR)]=v
g[int(z*SR):int(p*SR)]=0; g[int(CUT*SR):]=0; w=SR//10; cf*=smooth(g,w)[:,None]
air=bp(noise(N/SR+1)[:N],70,700)*(1+.35*np.sin(2*np.pi*np.arange(N)/SR/7.3)); air*=.011/rms(air)*smooth(np.where(g==.12,1.,.15)*(g>0),w)   # soft outdoor / room air away from the cafe
mix=voice+m+cf+fx+air[:,None]; mix=np.tanh(mix*.8)/.8; sf.write("out/mix_raw.wav",mix,SR,subtype="FLOAT")
j=json.loads(re.search(r"\{[^{}]*\}\s*$",subprocess.run(["ffmpeg","-i","out/mix_raw.wav","-af","loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr).group())
subprocess.run(["ffmpeg","-v","error","-y","-i","out/mix_raw.wav","-af",f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true","-ar","48000","out/mix_full.wav"],check=True)
print("end",round(END,2),"bpm",round(60/beat,1),"effects",len(E),"raw LUFS",j["input_i"]); [print(f"{a:6.1f}-{b:6.1f} {q} {d:+}") for a,b,q,d in M]
