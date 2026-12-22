"""Score + sound effects, all synthesised. Reads cues.json and timeline.json, writes audio/mix.wav"""
import numpy as np, json, soundfile as sf
from scipy.signal import lfilter,butter,sosfilt,resample_poly,fftconvolve
SR=44100; R=np.random.default_rng(7); T=json.load(open('src/timeline.json')); CU=json.load(open('audio/cues.json')); N=int((T['dur']+1)*SR)
sc={s['name']:(s['t0'],s['t1']) for s in T['scenes']}; LN=T['lines']; W=lambda i,k:LN[i]['words'][k][1]
tt=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:R.normal(0,1,int(d*SR))
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2): return sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
ex=lambda d,k:np.exp(-tt(d)*k)
def sw(f0,f1,d,curve=1): p=(tt(d)/d)**curve; return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**p)/SR)
def env(x,a=.005,r=.03):
    n=len(x);a=min(int(a*SR),n//2);r=min(int(r*SR),n//2);x=x.copy();x[:a]*=np.linspace(0,1,a);x[n-r:]*=np.linspace(1,0,r);return x
def put(L,t,x):
    m=max(int(t*SR)+len(x) for _ in [0]);b=L if len(L)>=m else np.concatenate([L,np.zeros(m-len(L))]);i=int(t*SR);b[i:i+len(x)]+=x;return b
def seq(*a):
    o=np.zeros(1)
    for t,x in a:o=put(o,t,x)
    return o
def voicey(f,d,form,vib=0,vr=6,rough=0):  # formant buzz for animals / voices
    t=tt(d);f=np.broadcast_to(f,len(t)) if np.ndim(f)==0 else np.interp(t/d,np.linspace(0,1,len(f)),f)
    ph=2*np.pi*np.cumsum(f*(1+vib*np.sin(2*np.pi*vr*t)))/SR; x=sum(np.sin(k*ph)/k for k in range(1,22)); 
    if rough:x=x*(1-rough*(.5+.5*np.sign(np.sin(2*np.pi*vr*t))))
    return sum(g*bp(x,c*.85,c*1.15,1) for c,g in form)
def bleat(f=330,d=.75): return env(voicey([f*.95,f*1.05,f,f*.85],d,[(750,1),(1500,.8),(2700,.5)],.05,9,.75)*.5,.03,.15)
def thud(f=90,d=.35): return sw(f*1.8,f*.6,d,.5)*ex(d,11)+lp(nz(d),400)*ex(d,25)*1.2
def bed(d,x,fade=.6): return env(x[:int(d*SR)],fade,fade)
def pop(f=420): return env(sw(f,f*2.4,.075,.7)*ex(.075,22),.002,.01)
def crash(d=1.4): return seq((0,thud(70,.6)*1.4),*[(R.random()*.5,bp(nz(.12),500+R.random()*2500,4000)*ex(.12,30)*(1-i/18)) for i in range(16)],(0,lp(nz(d),1800)*ex(d,5)*.8))
def bell(f,d=1.2,k=4): return sum(g*np.sin(2*np.pi*f*h*tt(d))*ex(d,k*(1+.4*i)) for i,(h,g) in enumerate([(1,1),(2.76,.45),(5.4,.2)]))
def birds(d):
    o=np.zeros(int(d*SR))
    for _ in range(int(d*1.1)):
        t0=R.random()*max(.1,d-1);f=2600+R.random()*1800
        for j in range(R.integers(2,5)):
            x=env(sw(f,f*(1.25 if j%2 else .8),.07),.01,.03)*.25;i=int((t0+j*.11)*SR)
            if i+len(x)<len(o):o[i:i+len(x)]+=x
    return bed(d,o)
def crick(d): t=tt(d);return bed(d,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*32*t)>0)*(((t%.9)<.28)*1.)*.3)
def murmur(d,f0=180,f1=900): return bed(d,bp(nz(d),f0,f1)*(1+.5*lp(nz(d),3)*40)*.5)
def fx(n,d):
    if n=='wind':return bed(d,bp(nz(d),200,900)*(1+.6*np.sin(tt(d)*.9))*.5)
    if n=='bleat':return bleat()
    if n=='bleat2':return bleat(420,1.0)
    if n=='pop':return pop()
    if n=='pop2':return seq((0,pop(700)*.8),(.02,bp(nz(.15),800,5000)*ex(.15,30)*.4))
    if n=='stamp':return seq((0,thud(120,.2)),(0,bp(nz(.05),1500,5000)*ex(.05,70)*.7))
    if n in('whoosh','swipe'):x=nz(.4);return env(bp(x,400,3000)*np.sin(np.pi*tt(.4)/.4)**2,.02,.1)
    if n=='bleep':return env(np.sign(np.sin(2*np.pi*1000*tt(.24)))*.25)
    if n=='slideup':return env(sw(350,1300,.6)*.4,.03,.1)
    if n=='slidedown':return env(sw(1300,260,1.6)*.4,.03,.2)
    if n=='falling':return env(sw(1700,300,2.3)*.35*(1+.1*np.sin(2*np.pi*7*tt(2.3))),.05,.05)
    if n=='boom':return seq((0,thud(60,.9)*1.5),(0,lp(nz(.6),900)*ex(.6,9)*.7))
    if n=='nohit':return seq((0,thud(48,1.6)*2),(0,lp(nz(1.6),1500)*ex(1.6,4)*.9),(0,sum(np.sin(2*np.pi*f*tt(2.2))*ex(2.2,2) for f in(65.4,98,130.8,196))*.35),(.35,lp(nz(1.6),700)*ex(1.6,2.5)*.3),(.7,lp(nz(1.6),500)*ex(1.6,2.5)*.2))
    if n=='ding':return bell(1318)*.5
    if n=='boing':t=tt(.5);return env(np.sin(2*np.pi*np.cumsum(180+120*np.sin(2*np.pi*14*t)*ex(.5,5)+t*200)/SR)*ex(.5,5))
    if n=='birds':return birds(d)
    if n=='steps':return seq(*[(i*.29,thud(150,.09)*.5) for i in range(5)])
    if n=='gears':return seq(*[(i*.13,bp(nz(.03),1800,4500)*ex(.03,120)) for i in range(20)])
    if n=='click':return seq((0,bp(nz(.03),1200,6000)*ex(.03,120)*2),(.06,thud(200,.12)))
    if n=='scratch':return seq(*[(i*.09,env(bp(nz(.07),2500,7000),.02,.03)*.6) for i in range(5)])
    if n=='chalk':return seq((0,bp(nz(.04),1500,6000)*ex(.04,90)),(.09,env(bp(nz(.12),2500,6500),.02,.05)*.5))
    if n=='ticks':return seq(*[(i*.09,bp(nz(.02),2500,6000)*ex(.02,200)) for i in range(18)])
    if n=='tick':return bp(nz(.03),2500,7000)*ex(.03,130)*1.5
    if n=='tock':return bell(760,.2,28)*.9
    if n=='door':return seq((0,env(voicey([210,260,230],.35,[(900,1),(1800,.6)],.03,20)*.12,.05,.1)),(.33,thud(110,.2)*.6))
    if n=='meow':return env(voicey([520,760,700,480],.55,[(1000,1),(2100,.7)],.02)*.35,.05,.15)
    if n=='meow2':return env(voicey([680,860,620],.4,[(1100,1),(2300,.7)],.02)*.3,.05,.12)
    if n=='purr':t=tt(d);return bed(d,lp(nz(d),320)*(.5+.5*np.sin(2*np.pi*24*t))*(.6+.4*np.sin(2*np.pi*.35*t))*1.5)
    if n=='city':return murmur(d,90,500)
    if n in('cafe','shop'):
        d=d or 5;x=murmur(d);return seq((0,x),*[(R.random()*(d-1),bell(2200+R.random()*900,.25,18)*.12) for _ in range(int(d))])
    if n=='office':return seq((0,bed(d,lp(nz(d),300)*.4)),*[(R.random()*(d-1),bp(nz(.02),1500,5000)*ex(.02,180)*.5) for _ in range(int(d*7))])
    if n=='night':return crick(d)*.5
    if n=='crickets':return crick(d or 3)
    if n=='climb':return seq(*[(i*.13,thud(260,.07)*.6) for i in range(6)])
    if n=='coo':return env(voicey([380,430,360,410,350],.7,[(420,1),(850,.3)],.05,16)*.5,.05,.2)
    if n=='fork':return bell(2700,.4,12)*.6
    if n=='whistle':return env(sw(1500,400,.55)*.4,.02,.02)
    if n=='thud':return thud(85,.4)*1.2
    if n=='munch':return seq(*[(i*.22,env(bp(nz(.1),700,3500),.01,.05)*(.8 if i%2 else .55)) for i in range(5)])
    if n=='snore':return env(bp(nz(1.6),120,700)*(.5+.5*np.sign(np.sin(2*np.pi*28*tt(1.6))))*np.sin(np.pi*tt(1.6)/1.6),.1,.2)
    if n=='ring':t=tt(.7);return env((np.sin(2*np.pi*1100*t)+np.sin(2*np.pi*1380*t))*(np.sin(2*np.pi*20*t)>0)*.3)
    if n=='ringall':return seq(*[(R.random()*.5,env(np.sin(2*np.pi*f*tt(.8))*(np.sin(2*np.pi*(14+i)*tt(.8))>0)*.14)) for i,f in enumerate([880,990,1100,1320,1480,1660,1760,1975,2093])])
    if n=='growl':return env(voicey([75,95,70],1.4,[(300,1),(700,.8),(1500,.4)],.04,27,.5)*.6,.1,.4)
    if n=='sad':return env(sw(392,370,.5)*.3,.05,.3)
    if n=='strain':return env(bp(nz(1.),200,900)*np.linspace(.1,1,int(SR))*(.6+.4*np.sin(2*np.pi*23*tt(1.)))*.7,.1,.1)
    if n=='slip':return env(sw(500,1500,.25)*.4)
    if n=='tuba':
        def b(f,d):t=tt(d);x=sum(np.sin(2*np.pi*f*k*t*(1+.004*np.sin(2*np.pi*5*t)))/k**.8 for k in range(1,14));return env(np.tanh(x*.9)*(.8+.2*np.sin(2*np.pi*31*t)),.03,.12)
        return seq((0,b(61,1.0)),(1.08,b(54,.35)*.6))
    if n=='march':
        o=np.zeros(int(6.4*SR));bt=.36
        for i in range(17):
            o=put(o,i*bt,(thud(75,.22)*.9 if i%2==0 else bp(nz(.13),900,6000)*ex(.13,26)*.55))
            o=put(o,i*bt+bt/2,bp(nz(.07),1500,7000)*ex(.07,45)*.25)
        for i,m in enumerate([72,72,76,79,76,79,84,None,83,79,81,79,77,74,72,None]):
            if m:o=put(o,i*bt,pluck_flute(m,bt*.95)*.5)
        return o[:int((LN['l3']['t1']-.25-sc['parade'][0]-.1)*SR)]
    if n=='crowdoh':return env(sum(voicey([f,f*.8],.9,[(550,1),(950,.7)],.01)*.12 for f in(150,190,220,260,310)),.1,.4)
    if n=='cheer':return env(sum(voicey([f,f*1.15,f],1.3,[(750,1),(1300,.7)],.02)*.1 for f in(180,230,290,350,430))+bp(nz(1.3),1200,6000)*(R.random(int(1.3*SR))>.6)*.25,.1,.5)
    if n=='squeak':return seq((0,env(sw(1800,2300,.09))*.4),(.14,env(sw(2200,1700,.12))*.4))
    if n=='run':return seq(*[(i*PI2,thud(170,.07)*.45) for i,PI2 in [(k,np.pi/17) for k in range(int(d/(np.pi/17)))]])
    if n=='reveal':return env(sum(np.sin(2*np.pi*f*tt(2.2)*(1+tt(2.2)*.012)) for f in(110,138.6,164.8,207.6))*np.linspace(0,1,int(2.2*SR))*.18,.2,.25)
    if n in('creak',):return env(voicey([140,190,150,230],.7,[(700,1),(1500,.7)],.04,31,.5)*.25,.05,.1)
    if n=='launch':return seq((0,env(bp(nz(1.2),250,2500)*np.linspace(0,1,int(1.2*SR))**.5,.05,.6)),(0,env(sw(120,700,1.2)*.5,.05,.4)),(0,thud(70,.4)))
    if n=='buzz':t=tt(.4);return env(np.sign(np.sin(2*np.pi*155*t))*.25*(1+.3*np.sin(2*np.pi*40*t)))
    if n=='blip':return env(sw(900,1300,.06)*.5)
    if n=='wood':return bell(520,.15,35)
    if n=='radio':return env(bp(nz(.28),900,3800)*.6*(R.random(int(.28*SR))>.3),.01,.05)
    if n=='choir':return env(sum(voicey(f,3.0,[(800,1),(1200,.7),(2800,.2)],.008,5)*.11 for f in(261.6,329.6,392,523.3)),.35,1.2)
    if n=='hiss':return bed(d or 3,hp(nz(d or 3),2500)*.5,.3)
    if n=='crash':return crash(1.8)*1.1
    if n=='crash2':return seq((0,crash(.6)*.6),*[(i*.07,bell(900+i*170,.2,20)*.5) for i in range(6)])
    if n=='record':return env(bp(nz(.35),600,4000)*np.abs(np.sin(2*np.pi*(3+tt(.35)*18)*tt(.35)))*1.2,.01,.03)
    if n=='splat':return seq((0,thud(130,.15)),(0,env(bp(nz(.22),500,2800)*ex(.22,14),.004,.05)*1.2))
    if n=='cry':return seq(*[(i*.42,env(voicey([620,760,560],.34,[(1000,1),(1700,.6)],.03,8)*.22,.04,.12)) for i in range(4)])
    if n=='bump':return thud(140,.12)
    if n=='paper':return env(bp(nz(.35),1500,7500)*np.abs(lp(nz(.35),30)*10+.3),.02,.12)
    if n=='bells':return seq(*[(i*.27,bell(f,1.6,2.5)*.35) for i,f in enumerate([1046,880,784,659,1046,784,880,659])])
    if n=='sigh':return env(bp(nz(.9),500,2200)*np.sin(np.pi*tt(.9)/.9)*.8,.2,.4)
    if n=='shutter':return seq((0,bp(nz(.03),2000,8000)*ex(.03,100)*1.4),(.09,bp(nz(.05),1500,6000)*ex(.05,70)))
    raise KeyError(n)
# ---------- instruments
hz=lambda m:440*2**((m-69)/12)
_c={}
def memo(f):
    def g(*a):
        k=(f.__name__,)+a
        if k not in _c:_c[k]=f(*a)
        return _c[k]
    return g
@memo
def uke(m,d=1.6):
    n=int(SR/hz(m));x=np.zeros(int(d*SR));x[:n]=lp(np.random.default_rng(m).uniform(-1,1,n),5200);g=.992
    a=np.zeros(n+2);a[0]=1;a[n]=-.5*g;a[n+1]=-.5*g;y=lfilter([1],a,x);return env(y/np.abs(y).max()*.6,.001,.15)
@memo
def mar(m,d=.7): t=tt(d);f=hz(m);return env((np.sin(2*np.pi*f*t)*ex(d,7)+.35*np.sin(2*np.pi*4*f*t)*ex(d,22)+.1*np.sin(2*np.pi*9.9*f*t)*ex(d,50))*.6,.002,.05)
@memo
def box(m,d=2.2): t=tt(d);f=hz(m);return env((np.sin(2*np.pi*f*t)*ex(d,2.6)+.25*np.sin(2*np.pi*2.01*f*t)*ex(d,5)+.12*np.sin(2*np.pi*5.4*f*t)*ex(d,16))*.45,.002,.2)
@memo
def bass(m,d=.5): t=tt(d);f=hz(m);return env((np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*ex(d,4)*.6,.006,.08)
@memo
def piano(m,d=2.8): t=tt(d);f=hz(m);return env(sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*ex(d,1.4+k*.9)/k**1.5 for k in range(1,8))*.5,.004,.4)
@memo
def pad(m,d): t=tt(d);f=hz(m);x=sum(np.sin(2*np.pi*f*(1+q)*t+i)+.3*np.sin(4*np.pi*f*(1+q)*t+i*2) for i,q in enumerate((-.003,0,.0035)));return env(x*.14,min(1.2,d*.35),min(1.4,d*.4))
@memo
def pluck_flute(m,d): t=tt(d);f=hz(m);return env((np.sin(2*np.pi*f*t+.12*np.sin(2*np.pi*5.5*t))+.25*np.sin(4*np.pi*f*t))*.35,.03,.08)
@memo
def shk(d=.06): return hp(np.random.default_rng(3).normal(0,1,int(d*SR)),5500)*ex(d,55)*.25
mus=np.zeros((N+SR*4,2))
def nt(t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i+len(x)>len(mus):return
    mus[i:i+len(x),0]+=x*g*(1-max(0,pan)*.6);mus[i:i+len(x),1]+=x*g*(1+min(0,pan)*.6)
Q={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'M7':(0,4,7,11),'m7':(0,3,7,10),'d':(0,3,6,9)}
def ch(s):
    r={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]];k=1
    if s[1:2] in('b','#'):r+=-1 if s[1]=='b' else 1;k=2
    return r,Q[s[k:]]
# the theme: (beat, scale midi, length) over C  F  C  G | Am F G C  (one bar = 4 beats)
TH=[(0,76),(1,79),(1.5,76),(2,72),(3,74),(4,77),(5,81),(5.5,79),(6,77),(8,76),(9,79),(9.5,76),(10,72),(11,69),(12,71),(13,74),(14,67),(16,72),(17,76),(17.5,74),(18,72),(19,69),(20,77),(21,76),(21.5,74),(22,72),(24,74),(25,71),(26,67),(27,71),(28,72),(30,79)]
PR=['C','F','C','G','Am','F','G','C']; PM=['Am','Dm','E7','Am','F','Dm','E7','Am']; PQ=['Am','E7','Am','A7','Dm','Am','E7','Am']
def play(t0,t1,style,bpm=112,key=0,prog=PR,g=1,mel=None,fade=.5,start=0):
    global mus
    keep=mus;mus=np.zeros_like(keep[:int((t1-t0+4)*SR)+SR]);b=60/bpm;bar=0;D=t1-t0
    while bar*4*b<D:
        r,q=ch(prog[bar%len(prog)]);r+=key;T0=bar*4*b;c=[48+r+i for i in q];lo=36+r if r<8 else 24+r
        w=lambda x:T0+(x+(.12 if x%1 and style in('bounce','sneak') else 0))*b
        if style=='bounce':
            for x in(0,2):nt(w(x),bass(lo+(7 if x else 0),.4),.9)
            for x in(1,3):
                for i,n in enumerate(c):nt(w(x)+i*.008,uke(n+12,.7),.33,.3)
            nt(w(1.5),uke(c[2]+12,.6),.2,.3);nt(w(3.5),uke(c[1]+12,.6),.2,.3)
            for x in np.arange(0,4,.5):nt(w(x),shk(),.35 if x%1 else .6,-.4)
        if style=='sneak':
            for x,k in((0,0),(1,2),(2,1),(3,2)):nt(w(x),uke(c[k],.35),.55,-.1)
            nt(w(0),bass(lo,.35),.8);nt(w(2),bass(lo+7,.35),.6);nt(w(2.5),shk(),.5,.4);nt(w(3.5),mar(c[1]+24),.2,.4)
        if style=='waltzbox':
            for k,x in enumerate((0,.67,1.33,2,2.67,3.33)):nt(w(x),box(c[[0,2,1,0,2,1][k]]+(12 if k%3 else 0),1.8),.32,-.2)
        if style=='finger':
            for k,x in enumerate(np.arange(0,4,.5)):nt(w(x),uke(c[[0,2,1,2,0,2,1,2][k]]+(0 if k%4==0 else 12),1.8),.36 if k%4 else .5,.15)
            nt(w(0),bass(lo,1.2),.4)
        if style=='piano':
            nt(w(0),piano(lo+12),.5);nt(w(0),pad(c[1]+12,4*b+1),.35);nt(w(0),pad(c[2],4*b+1),.4)
            for k,x in enumerate((1,2,3)):nt(w(x),piano(c[[1,2,1][k]]+12),.22)
        if style=='pad':
            for n in c:nt(w(0),pad(n+12,4*b+1.5),.4)
            nt(w(0),pad(lo+12,4*b+1.5),.5)
        if style=='gallop':
            for x in np.arange(0,4,.5):nt(w(x),bass(lo+(7 if x%1 else 0),.25),.7)
            for x in(.5,1,1.5,2.5,3,3.5):
                for n in c:nt(w(x),uke(n+12,.4),.2,.3)
            for x in np.arange(0,4,.25):nt(w(x),shk(),.4,-.4)
        bar+=1
    if mel:
        ins,oc,mg=mel;L=8*4*b;k=0
        while k*L<D:
            for x,m in TH:
                h=m+key+oc
                if prog is not PR: # follow the minor harmony
                    r,q=ch(prog[int(x//4)%len(prog)]);opts=[p for p in range(h-4,h+5) if (p-r-key)%12 in q];h=min(opts,key=lambda p:abs(p-h)) if x%1==0 else h-0
                    if x%1:continue
                tm=k*L+x*b
                if tm<D-.1:nt(tm,ins(h),mg,.1)
            k+=1
    seg=mus;mus=keep;n=int(D*SR);tail=int(fade*SR);e=np.ones(len(seg));e[n:]=0;e[max(0,n-tail):n]=np.linspace(1,0,min(tail,n))**1.5;e[:200]=np.linspace(0,1,200)
    i=int(t0*SR);m=min(len(seg),len(mus)-i);mus[i:i+m]+=seg[:m]*e[:m,None]*g
s=lambda n,k=0:sc[n][k]
play(.2,s('title'),'sneak',104,0,PQ,.9,(mar,0,.3),1.)
# title fanfare
t=s('title')
for x,c in((.25,(60,64,67)),(.5,(60,65,69)),(.75,(62,67,71)),(1.05,(64,67,72)),(1.35,(65,69,74)),(1.98,(48,60,67,72,76,79))):
    for m in c:nt(t+x,uke(m,2),.5);nt(t+x,piano(m,2),.35)
    nt(t+x,bass(c[0]-24 if c[0]>50 else 36,.6),1)
play(t+2.6,s('title',1),'bounce',120,0,PR,.8,None,.3)
play(s('school')+.2,W('b10',4),'waltzbox',88,5,PR,1.,(box,0,.4),1.2)
play(s('hall')+.1,s('street')-.1,'bounce',112,0,PR,.85,(mar,0,.42))
play(s('street'),s('cafe')-.1,'bounce',116,2,PR,.85,(uke,0,.42))
play(s('cafe'),LN['f6']['t1']-.1,'sneak',112,-3,PQ,.9,None,.15)
play(s('office')+.2,s('home')-.2,'bounce',118,-2,['C','A7','D7','G7','C','A7','D7','G7'],.8,(mar,-12,.36))
play(s('home'),W('h2',7)-.1,'sneak',112,0,PQ,.8,None,.2)
play(LN['h3']['t0']-.4,s('bed')-.1,'sneak',126,-2,PQ,1.,(mar,-12,.4),.4)
play(s('bed')+.3,s('june')-.2,'waltzbox',62,0,PR,.8,(box,0,.36),2.)
play(s('june')+.2,LN['j6']['t0'],'finger',84,5,PR,.95,(piano,-12,.42),1.)
play(LN['j6']['t0']+.3,s('week')-.1,'piano',66,-3,['Am','F','C','G'],.8,None,1.5)
play(LN['k2']['t0']-.2,LN['k10']['t0']-.3,'gallop',132,0,['C','D7','F','G7'],.75,(mar,0,.35),.1)
play(LN['k10']['t0'],s('goat')-.1,'sneak',100,0,PQ,.85,None,.4)
play(s('goat')+.1,LN['l2']['t0']-.2,'bounce',100,7,PR,.7,(uke,-12,.4),.2)
play(s('cake'),s('run')-.1,'waltzbox',108,2,PR,.9,(box,0,.4),.3)
play(s('run'),s('picnic'),'gallop',150,2,PM,.85,(mar,0,.4),.3)
play(LN['m2']['t0'],LN['m3']['t1']-1.7,'sneak',96,0,PQ,.9,None,.3)
play(s('sky2')+1,LN['n4']['t0']+.8,'pad',60,5,['F','C','F','C'],.8,None,1.)
play(LN['n6']['t0'],s('look')-.3,'piano',58,-3,['Am','F','Dm','E7'],.75,None,1.5)
play(s('look')+.3,LN['o4']['t1']+1.4,'piano',63,-3,['Am','F','C','G','Am','F','Dm','E7'],.9,(piano,-12,.3),1.5)
# tension under the word
x=LN['p3']['t0'];y=LN['p8']['t0'];d=y-x-.05
for i,m in enumerate((33,40,45,46)):nt(x,env(pad(m+12,d)*np.linspace(.15,1.4,int(d*SR)),.2,.02),.9)
for k in range(int(d/.5)):nt(x+k*.5,thud(60,.2),.1+.3*k*.5/d)
play(LN['p13']['t0'],W('p14',14)-.4,'finger',92,0,PR,.85,(mar,0,.35),.3)
play(LN['q1']['t0'],LN['q2']['t1'],'pad',60,0,['C','F','G','G'],.8,None,.6)
play(s('talk')+.2,LN['s4']['t0']-.3,'finger',72,5,['F','C','Dm','Am'],.7,None,.8)
play(s('memory')+.4,LN['t5']['t0']-.4,'waltzbox',70,5,['F','Dm','Am','C'],.9,(box,0,.3),1.)
play(LN['t5']['t0']-.4,s('deliver')-.2,'finger',84,5,PR,1.15,(piano,-12,.5),2.)
play(LN['t5']['t0']-.4,s('deliver')-.2,'pad',84,5,PR,.6,None,2.)
play(s('deliver'),s('monday')-.1,'bounce',126,5,PR,.8,(box,0,.4))
play(s('monday')+.1,LN['w6']['t1'],'bounce',116,0,PR,.85,(mar,0,.42),.2)
play(LN['w7']['t0'],s('fade')-.2,'bounce',116,2,PR,.85,(uke,0,.42))
play(s('fade'),s('gary')-.2,'finger',84,0,['Am','F','C','G','F','G','C','C'],.9,None,.8)
play(s('gary'),LN['y2']['t1']+.3,'sneak',104,0,PQ,.9,None,.1)
play(s('end')+.4,LN['z4']['t1']+.1,'finger',76,5,PR,.8,None,1.)
play(LN['z5']['t0']+.4,s('credits')-.3,'finger',88,5,PR,1.05,(piano,-12,.5),1.);play(LN['z5']['t0']+.4,s('credits')-.3,'pad',88,5,PR,.5,None,1.)
play(s('credits'),T['dur']-.3,'bounce',122,0,PR,1.,(mar,0,.5),1.)
# reverb
ir=np.random.default_rng(5).normal(0,1,(int(1.1*SR),2))*np.exp(-np.arange(int(1.1*SR))/SR*5.5)[:,None];ir=np.stack([lp(ir[:,k],4200) for k in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
mus=mus[:N];wet=np.stack([fftconvolve(mus[:,k],ir[:,k])[:N] for k in(0,1)],1);mus=mus*.85+wet*.28
sx=np.zeros(N)
FXG={'birds':.35,'city':.5,'cafe':.3,'wind':.32,'office':.35,'crickets':.5,'night':.5,'run':.8}
for n,t0,g,d in CU:
    x=fx(n,d);p=np.abs(x).max()+1e-9;x=x/p;i=max(0,int(t0*SR));m=min(len(x),N-i);sx[i:i+m]+=x[:m]*g*.42*FXG.get(n,1)
rv=fftconvolve(sx,ir[:,0])[:N];sfxs=sx[:,None]*.95+rv[:,None]*.1
v,sr=sf.read('audio/voice.wav');v=resample_poly(v,147,80)[:N];v=np.pad(v,(0,N-len(v)));v=hp(v,75)
vm=np.clip(lp(np.abs(v),4)*22,0,1);vm=np.maximum(vm,0);duck=1-.52*vm
mix=v[:,None]*1.5+mus*.34*duck[:,None]+sfxs*(1-.25*vm)[:,None]
mix=np.tanh(mix*1.02)
print('peak',np.abs(mix).max(),'voice rms',np.sqrt((v**2).mean()),'mus rms',np.sqrt((mus**2).mean())*.34,'sfx',np.sqrt((sx**2).mean()))
sf.write('audio/mix.wav',mix[:int(T['dur']*SR)].astype(np.float32),SR)
