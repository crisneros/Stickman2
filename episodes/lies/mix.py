"""Soundtrack for the lies episode -> out/mix_lies.wav (run from the repo root, after engine/assemble.py lies)"""
import json, re, subprocess, sys, numpy as np, soundfile as sf
sys.path.insert(0,"engine"); from sfx import *
from scipy.ndimage import uniform_filter1d as smooth
EP="episodes/lies"; V=json.load(open(f"{EP}/voice.json")); W=V["words"]; END=V["duration"]+2.0; N=int(END*SR)
k=lambda s: re.sub(r"[^a-z']","",s.lower()); KW=[k(w["w"]) for w in W]; cur=-1
def find(ph,i=0,n=1):
    p=[k(w) for w in ph.split()]
    for j in range(i,len(W)):
        if KW[j:j+len(p)]==p:
            n-=1
            if n==0: return j
    raise SystemExit("no phrase "+ph)
first=lambda ph,n=1: W[find(ph,0,n)]["s"]
def at(ph):
    global cur; cur=find(ph,cur+1); return W[cur]["s"]
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x: np.sqrt((x**2).mean())
fx=np.zeros((N,2))
def put(x,t,db,pan=0):
    x=x/np.abs(x).max()*10**(db/20); a=max(0,int(t*SR)); b=min(N,a+len(x))
    if b>a: fx[a:b]+=np.stack([x*min(1,1-pan),x*min(1,1+pan)],1)[:b-a]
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
def vib(d=.34): t=T(d); return (np.sin(2*np.pi*155*t)+.5*np.sin(2*np.pi*310*t)+.25*np.sin(2*np.pi*620*t))*(.6+.4*np.sin(2*np.pi*28*t))*np.minimum(1,np.minimum(t,d-t)*60)
def ring(): a=np.zeros(int(.95*SR)); [a.__setitem__(slice(int(s*SR),int(s*SR)+len(x)),x) for s,x in ((0,beep(880,.14)),(.17,beep(1109,.14)),(.34,beep(880,.14)),(.51,beep(1109,.2)))]; return a
def sip(d=.5): t=T(d); return bp(noise(d),1500,5200)*np.sin(np.pi*t/d)**2*(1+.5*np.sin(2*np.pi*23*t))
def crackle(d=1.4): x=noise(d); return bp(x*(np.abs(noise(d))>np.abs(noise(d)).max()*.62),700,7000)*3+bp(x,90,420)*.5
def squeak(d=.9): t=T(d); f=330+90*np.sin(2*np.pi*1.3*t); return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.2*np.sin(np.pi*t/d)*(.5+.5*np.sin(2*np.pi*31*t))
E=[]; M=[]; ROOM=[]; HUSH=[]
def ticks(a,b,gap,db,fq=2000):
    while a<b: E.append((tick(fq),a,db)); a+=gap
def steps(a,b,gap=.17,db=-24):
    while a<b: E.append((step(),a,db)); a+=gap
def e(c,*s):
    t=at(c); [E.append((x,t+(r[0] if r else 0),db)) for x,db,*r in s]; return t
lost=lambda o=-.1: ((vib(),-15,o),(ding((880,620),.5),-21,o+.12)); won=lambda o=-.1: ((vib(),-17,o),(kaching(),-19,o+.1))
# 1. the rule
E.append((alarm(.55),.02,-17)); e("just five",(whoosh(.5),-30)); e("Your phone buzzes",(vib(.5),-13,.1)); e("Minus",(ding((880,620),.5),-19),(thud(.3,70),-18)); e("Two hours",(whoosh(.3),-22),(scratchy(),-20,.5)); e("I'm already",(pop(700),-18)); e("Minus",*lost())
r=at("So you run"); steps(r,r+1.4,.16,-23); M.append((.0,first("You are still")-.05,"A",0)); M.append((first("So you run")-.05,first("Do you really")-.1,"A",0))
e("grab",(bell(),-21)); e("wet sock",(spring_(),-21)); e("Minus",*lost()); e("Plus",*won()); e("She looks at you",(whoosh(.25),-25)); e("You look at her",(whoosh(.25),-25)); e("No"); e("And nothing happens"); g=e("And that is when",(ding(),-18,.55))
e("Every lie",(whoosh(.3),-22),(pop(),-20,.2)); e("costs",(thud(.3,70),-15)); e("goes",(whoosh(.7),-22)); e("lied to",(kaching(),-18)); e("So who got",(pop(500),-24)); q=at("The alarm clock"); M.append((g,q-.05,"A",-1)); E+=[(alarm(.3),q,-21),(fanfare(),q+.25,-19)]
b=e("By noon",*[(pop(420+45*i),-25,i*.07) for i in range(11)]); e("But it is"); e("he can lift",(clink(),-19)); e("He can not",(thud(.5,55),-14)); e("Minus",*lost()); e("A man online",(pop(),-22)); e("He is not",(powerdown(.7),-19)); n=e("And nine hundred",(pop(),-24)); ticks(n+.2,n+1.9,.05,-27,3000); o=at("Ouch"); M.append((b,o-.1,"A",0)); E.append((boom(2),o-.05,-11)); 
# 2. everybody pays
b=e("Then there is",(bell(),-22)); [e(c,(vib(.25),-17,.45)) for c in ("One owner","Never crashed","Runs like")]; e("That is three",*[(ding((880,620),.3),-22,i*.14) for i in range(3)]); l=e("By lunch",(powerdown(1.4),-17)); ticks(l,l+1.4,.06,-28,2800); M.append((b,l-.05,"A",0))
z=e("And when you go",(boom(1.2),-20)); e("the bank",(thud(.4,60),-16)); e("His car",(thud(.3,80),-13,.3)); e("His house",(thud(.3,80),-13,.3)); e("Even his tie",(whoosh(.5),-19,.15)); rm=e("Remember that",(boom(1.8),-19)); y=at("You open a new"); M.append((z,y-.1,"C",0)); E.append((pop(),y,-20)); ticks(y+.2,y+1.8,.07,-31,2400); e("conditions",(pop(900),-19,.1)); e("Minus",*lost()); e("Nobody",(squeak(.8),-31,.5))
p=e("And then a politician",(whoosh(.4),-22),(fanfare(),-21,.2)); M.append((y,p-.05,"A",-1)); e("Fifty",*[(pop(400+50*i),-27,i*.07) for i in range(8)]); e("He looks into",(whoosh(.4),-26)); e("And he says"); i=e("I only care",(shimmer(),-26,.5)); M.append((p,i-.1,"B",-1))
m=e("Let's do",(whoosh(.3),-22)); e("One lie",(pop(450),-18)); e("fifty",(pop(600),-18)); e("one hundred",(pop(750),-18)); f=e("five billion",(boom(2),-12),(kaching(),-15)); M.append((m,f-.05,"A",0)); e("For one"); e("Fifty",*[(vib(.3),-19,i*.13) for i in range(9)]); e("His phone",(whoosh(.3),-18),(crackle(),-17,.1))
# 3. the business
g=e("And that gives",(ding(),-19,.5)); e("costs",(thud(.3,80),-17)); e("pays",(kaching(),-17)); b=at("You build"); [E.append((thud(.15,180),b+.12+.28*i,-17)) for i in range(4)]; u=e("You put up",(pop(),-20)); e("How are you",(bell(),-21)); M.append((g,W[cur]["s"]-.1,"A",0)); a=at("A man walks"); steps(a,a+.9,.3,-24); e("His eye",(squeak(.9),-26)); e("Plus",*won()); M.append((a,W[cur]["s"]-.15,"A",-4)); w=W[cur]["s"]
e("A woman is",(whoosh(.3),-26)); e("Plus",*won()); c=e("Even the clown",(squeak(.3),-22,.2),(squeak(.3),-22,.7),(squeak(.3),-22,1.2)); M.append((w,c-.05,"A",0)); M.append((c,at("Plus")-.15,"B",-1)); E+=[(x,W[cur]["s"]+o,d) for x,d,o in won()]
t=at("Three hundred"); [E.append((kaching(),t+.1+i*.22,-23)) for i in range(7)]; e("thirty thousand",(kaching(),-14)); e("Every",(thud(.3,80),-15,.15)); e("You buy a house",(pop(),-20),(thud(.3,80),-15,.5)); e("You buy a bigger",(pop(400),-18),(thud(.4,65),-14,.6)); e("You buy a coffee",(shimmer(),-24,1.4))
d=at("But on day"); M.append((t,d-.1,"A",1)); steps(d,d+1.6,.42,-23); tr=at("Terrible"); M.append((d,tr-.1,"A",-3)); e("And I hate",(pop(300),-24)); h=e("He talks for",(whoosh(.3),-24)); ticks(h,h+1.6,.25,-23); M.append((first("My back hurts"),h+1.6,"A",-3)); e("The truth is",(pop(),-19),(ding(),-21,.1)); b=at("By day thirty"); E.append((bp(noise(2.6),200,900)*np.sin(np.pi*T(2.6)/2.6),b,-27)); e("Your phone goes",(powerdown(.8),-25)); e("Except once",(vib(.5),-17,.35)); x=e("Every night"); M.append((x,at("Plus")-.2,"C",-3)); E+=[(vib(.5),W[cur]["s"]-.1,-14),(ding(),W[cur]["s"]+.05,-22)]; ticks(x,x+2,.5,-24)
# 4. mom
e("You check"); mm=e("It's your mom",(boom(2.2),-15)); w=at("She calls you"); [e(c,(pop(500),-27)) for c in ("I'm fine","I already ate","And the house")]; t=e("Three lies",(boom(1.6),-17)); M.append((w,t-.1,"B",0)); q=e("For thirty",*[(tick(2200),-24,i*.022) for i in range(30)]); e("nine thousand",(boom(2),-13)); e("That is everything")
c=at("You look at"); e("Eight forty",(thud(.5,55),-11)); s=e("In twenty",(riser(1.6),-26)); e("Below zero",(boom(1.5),-17)); e("bank",(thud(.4,65),-14,.2)); e("You try",*[(beep(440,.3),-27,i*.6) for i in range(2)]); e("Her phone is off",(powerdown(.9),-18)); r=at("So you run"); ticks(c,r,.5,-21); M.append((c,r-.05,"C",0)); steps(r,r+.9,.15,-20)
e("You own",(pop(),-21)); e("car",(thud(.3,90),-16,.05)); e("Eight fifty",(thud(.5,55),-10)); z=e("Eight fifty five",(thud(.5,55),-10)); steps(z+.3,z+1.3,.14,-20); e("Eight fifty nine",(thud(.5,55),-8)); e("You can see"); i=at("It is dark"); ticks(r,i+1.2,.25,-22); M.append((r,i+1.1,"C",3)); pr=at("And your phone"); E+=[(ring(),pr-.75,-15),(ring(),pr+.35,-21)]; e("Mom stop",(whoosh(.25),-19)); HUSH.append((pr+1,W[cur]["s"])); j=e("Just open")
o=at("The door opens"); E+=[(scratchy(),o-.15,-26),(thud(.3,90),o-.3,-22)]; e("The fridge",(pop(200),-22),(shimmer(),-34,.3)); HUSH.append((o+.5,first("You try to give")-.2)); cur=find("Nothing",cur); 
# 5. soup
b=at("You try to give"); E.append((scratchy(),b+.2,-30)); e("She says no",(pop(300),-22)); e("So she makes",(clink(),-22,.3),(clink(),-23,.9)); e("It tastes",(sip(.5),-21,-.05),(spring_(),-22,.9)); d=at("Do you like"); M.append((b,d-.1,"B",0)); e("You look at the soup"); e("You look at her"); s=e("And you smile",(shimmer(),-27,.3)); I=at("It's the best"); [e("Plus",*won()) for _ in range(3)]; e("She looks at the",(whoosh(.2),-28)); e("And she starts",(pop(),-25)); l=at("You lie about"); [E.append((kaching(),l+.2+i*.3,-25)) for i in range(8)]; e("Ninety",(pop(),-20)); e("Nine thousand",(kaching(),-14),(fanfare(),-20,.1)); e("dollars",(thud(.3,80),-15,.1)); M.append((I,at("At the door")-.3,"B",1)); M.append((W[cur]["s"],at("You look her")-.1,"B",-3)); e("I promise",(tick(1500),-60)); mn=at("Minus"); E+=[(vib(.5),mn-.12,-10),(ding((880,620),.6),mn+.02,-16)]; M.append((mn+1.25,END-.05,"A",1)); E.append((thud(.3,70),mn+1.2,-16))
ROOM+=[(first("It tastes like")-1.2,first("And the money goes"),.8),(first("You buy a coffee"),first("But on day"),.8)]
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
cf=load("audio/cafe.mp3"); cf=np.tile(cf,(int(N/len(cf))+1,1))[:N]; cf*=10**(-24/20)*rms(voice)/rms(cf); g=np.full(N,.12)
for a,b,v in ROOM: g[int(a*SR):int(b*SR)]=v
for a,b in HUSH: g[int(a*SR):int(b*SR)]=.04
w=SR//10; cf*=smooth(g,w)[:,None]
air=bp(noise(N/SR+1)[:N],70,700)*(1+.35*np.sin(2*np.pi*np.arange(N)/SR/7.3)); air*=.011/rms(air)*smooth(np.where(g==.12,1.,.15)*(g>0),w)   # soft outdoor / room air away from the cafe
mix=voice+m+cf+fx+air[:,None]; mix=np.tanh(mix*.8)/.8; sf.write("out/mix_raw_lies.wav",mix,SR,subtype="FLOAT")
j=json.loads(re.search(r"\{[^{}]*\}\s*$",subprocess.run(["ffmpeg","-i","out/mix_raw_lies.wav","-af","loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr).group())
subprocess.run(["ffmpeg","-v","error","-y","-i","out/mix_raw_lies.wav","-af",f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true","-ar","48000","out/mix_lies.wav"],check=True)
print("end",round(END,2),"bpm",round(60/beat,1),"effects",len(E),"raw LUFS",j["input_i"]); [print(f"{a:6.1f}-{b:6.1f} {q} {d:+}") for a,b,q,d in M]
