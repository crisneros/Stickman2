"""Sound for the style reel: the film's sneaking tune played by four different bands, each look with its own effects, the same narrator.
Every part is a 2 s title card (one bar) plus the 12 s scene, all at 120 bpm, so the beat never stops.   python3 src/sound.py  ->  audio/reel.wav"""
import sys,os,json,hashlib,pickle,subprocess
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FILM=os.path.join(HERE,'..','broken-things'); os.chdir(FILM); sys.path.insert(0,FILM)
import numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
import band; from band import Cue,INS,ch,voice as vo_,nn,kw,ir,lufs,rcym
import sfx; from sfx import mk,bell,tree,thud,pop,tick,puff,cloth,nz,bp,lp,hp,ex,env,seq,sw,nm,hz,tt,step,mk as rec
SR=48000; CD=2.0; DUR=12.0; PART=CD+DUR; GRID0=6.25; GRID=DUR-GRID0; HOLD=3.25; STY=('clay','paper','water','hose')
INS.update(kal=(108,-.08,-21,.3,.004),uke=(24,.24,-25,.24,.003),banjo=(105,.28,-26,.2,.003),honky=(3,-.12,-21,.2,.004),sax=(65,.16,-23,.24,.008),tsax=(66,-.2,-24,.24,.008))
band.LEAD.update(flute=.055,clar=.05,slow=.18,horn=.085)   # measured: these samples speak late
s_=lambda t:t+CD-.25                      # scene seconds -> cue seconds (the cue starts on the card's first beat, .25 s in)
MEL=['F4:1. A4. D5. A4.','Bb4:1. G4. F4. -','E4:.5. F4. G4:1. Bb4. A4.','A4:.5. B4. C#5:1> - -']; BAS=['D2:1. - A1. -','G1:1. - D2. -','A1:1. C#2. G1. F1.','A1:1. E2. A1. -']; CS=[('Dm','Dm'),('Gm','Dm'),('A7','Dm'),('A7',None)]
def tune(C,p,v=84,tr=0,bars=(0,1,2,3),m=MEL):
    for i in bars: C.seq(p,4+4*i,m[i],v,tr)
def chords(C,p,lo,hi,v=62,n=3,at=(1,3),d=.3,roll=0,cs=CS):
    for i in range(4):
        for k,c in enumerate(cs[i]):
            if not c: continue
            r,pc,bs=ch(c); q=vo_(pc,lo,hi,C.prev.get(p),n); C.prev[p]=q; t0=C.t(4+4*i+at[k]); [C.ns(p,t0+j*roll,d,m,v-3*j) for j,m in enumerate(q)]
def run(C,p,v=84,tr=0,scale='D5 E5 F#5 G5 A5 B5 C#6'.split()):   # one note for every running step
    for i,n in enumerate(scale): C.ns(p,s_(10.583+i/6),.12,nn(n)+tr,v+2*i)
def looks(C,p,v=78,tr=0,d=.13):           # left ... right ... behind you
    for t,a,b in ((7.9,'Bb3','A3'),(8.4,'G#3','A3'),(8.95,'F3','E3')): C.ns(p,s_(t),d,nn(a)+tr,v); C.ns(p,s_(t)+.17,d*1.3,nn(b)+tr,v-8)
def oom(C,b='bass',c='pizz.c',v=84,ct=('F#3 A3 D4','G3 A3 C#4')):
    for t,n in ((10.25,'D2'),(10.75,'D2'),(11.25,'A1'),(11.75,'D2')): C.ns(b,s_(t),.2,n,v)
    for t,k in ((11.0,0),(11.5,1)): C.ns(c,s_(t),.14,ct[k].split(),v-12)
def clay():
    C=Cue('clay',0,120,.6); C.seq('clar',0,'D5:1. - A4:.5. B4. C#5:1.',80); C.seq('bsn',0,'D2:1. A2. E2. A1.',82); C.n('pizz',0,.3,['F3','A3','D4'],90); C.n('mar',0,.3,['D4','F4','A4'],80); C.n('pizz.c',1,.3,['F3','A3'],64); C.n('pizz.c',3,.3,['G3','C#4'],64)
    tune(C,'pizz',88); tune(C,'mar',84); tune(C,'clar.h',70,0,(2,3)); [C.seq('bsn',4+4*i,BAS[i],84,12) for i in range(4)]; [C.seq('bass',4+4*i,BAS[i],70) for i in range(4)]; chords(C,'pizz.c',52,66)
    C.seq('ocar',11,'A5:.5. D6.',64); C.seq('ocar',7.5,'F5:.5.',50); C.ns('oboe',s_(5.55),.16,'E5',84); C.ns('oboe',s_(5.75),.34,'Eb5',78)
    for i in range(19): C.n('drum',i,.1,77 if i%2 else 76,66-(i%2)*12); C.n('drum',i+.5,.08,70,34)
    for p,n in (('str',['D4','F#4','A4']),('horn',['F#3','A3']),('mar.h',['D5','F#5','A5']),('timp',['D2']),('pizz',['D3','D4'])): C.ns(p,s_(7.35),.2,n,92)
    C.ns('drum',s_(7.35),.3,55,58); C.ns('trem',s_(7.65),1.75,['D3','A3'],44); looks(C,'bsn',84); looks(C,'pizz',74); [C.ns('mar',s_(t),.1,'D5',44) for t in (8.25,8.75,9.25)]
    for t,v in ((9.98,80),(10.25,96)):
        for p,n in (('tpt',['A4','D5']),('horn',['D4','F#4']),('tbn',['D3','A3']),('str',['F#4','A4','D5'])): C.ns(p,s_(t),.13 if t<10 else .30,n,v)
    run(C,'mar',88); run(C,'pizz',84); run(C,'clar.h',72); oom(C,'bsn','pizz.c'); oom(C,'tuba.h','pizz.c',70); [C.ns('drum',s_(10.583+i/6),.08,76 if i%2 else 77,60) for i in range(7)]
    for p,n in (('str',['D4','F#4','A4','D5']),('tpt',['D5']),('mar',['D5','D6']),('timp',['D2']),('horn',['F#3','A3'])): C.ns(p,s_(11.75),.18,n,98)
    C.ns('drum',s_(11.75),.3,55,64); return C,(.9,1.3,.55)
def paper():
    C=Cue('paper',0,120,.58)
    def strum(t,q,v,up=0,d=.34): q=q.split(); q=q[::-1] if up else q; [C.ns('uke',t+.013*j,d,n,v-4*j) for j,n in enumerate(q)]
    U={'Dm':'A4 D5 F5 A5','Gm':'G4 D5 G5 Bb5','A7':'G4 C#5 E5 A5','D':'A4 D5 F#5 A5'}
    strum(0,U['Dm'],84); strum(C.t(1.5),U['Dm'],60,1,.15); strum(C.t(2),U['A7'],74); strum(C.t(3.5),U['A7'],58,1,.15); C.seq('kal',0,'D5:1. - A4:.5. B4. C#5:1.',86); C.seq('bass',0,'D2:1. - A1. -',78); C.seq('glock.x',0,'D6:.5. A6. - - - - E6:.5. A6.',56)
    tune(C,'kal',90); tune(C,'glock.h',64,12); tune(C,'mbox.x',60,12); [C.seq('bass',4+4*i,BAS[i],84) for i in range(4)]
    for i in range(4):
        for k,c in enumerate((CS[i][0],CS[i][1] or 'A7')):
            b=4+4*i+2*k; strum(C.t(b+1),U[c],70); strum(C.t(b+1.5),U[c],48,1,.14)
            if i==3 and k==1: break
    for b in range(0,19):
        C.add(C.t(b),env(bp(nz(.05),2600,9000)*ex(.05,60),.002,.01)*.020,.1); C.add(C.t(b+.5),env(bp(nz(.09),3500,11000)*np.sin(np.pi*tt(.09)/.09),.004,.02)*.022,.1)
        if b%2: C.n('drum',b,.1,39,46)
    C.seq('kal',11,'A5:.5. D6.',62); C.ns('glock',s_(5.55),.1,'E6',60); C.ns('glock',s_(5.72),.3,'Eb6',54); t=s_(7.35); strum(t,U['D'],96); [C.ns('kal',t+.03*i,.5,n,86) for i,n in enumerate('D4 F#4 A4 D5'.split())]; C.ns('glock',t+.1,.5,['D6','F#6'],64); C.ns('bass',t,.3,'D2',92)
    looks(C,'kal',80,12); looks(C,'bass',70,-12); [C.ns('kal',s_(q),.1,'D5',46) for q in (8.25,8.75,9.25)]
    strum(s_(9.98),U['D'],78,0,.12); strum(s_(10.25),U['D'],98); [C.ns('glock',s_(9.98)+.055*i,.4,n,66) for i,n in enumerate('D6 F#6 A6 D7'.split())]; run(C,'kal',92); run(C,'glock',66,12); oom(C,'bass','uke',86,('A4 D5 F#5','G4 C#5 E5')); [C.ns('drum',s_(q),.1,39,56) for q in (10.75,11.25)]
    strum(s_(11.75),U['D'],100,0,.2); C.ns('kal',s_(11.75),.3,['D5','D6'],92); C.ns('glock',s_(11.75),.4,'D7',60); return C,(.7,1.0,.40)
def water():
    C=Cue('water',0,120,.5); M=['F4:1 A4 D5:1.5 A4:.5','Bb4:1 G4 F4:2','E4:.5 F4 G4:1 Bb4 A4','A4:.5 B4 C#5:1.9']; H=[['D3 A3 D4 F4 A4 F4 D4 A3']*1,['G2 D3 Bb3 D4 D3 A3 D4 F4'],['A2 E3 C#4 G4 D3 A3 D4 F4'],['A2 E3 G3 C#4 E4 G4 A4 C#5']]
    [C.ns('harp',.07*i,1.4,n,66+3*i) for i,n in enumerate('D2 A2 D3 F3 A3 D4 F4 A4 D5'.split())]; C.seq('flute',1.5,'A4:.5~ B4 C#5:1.4',72); C.n('slow',0,3.9,['D3','A3','F4'],62); C.n('cel',2,.8,['A5','E6'],50)
    for i in range(4):
        C.seq('harp',4+4*i,' '.join(n+(':.5~' if j==0 else '~') for j,n in enumerate(H[i][0].split()[:(8 if i<3 else 4)])),66)
    tune(C,'flute',84,12,(0,1,2,3),M); tune(C,'clar.h',74,0,(0,1,2,3),M); C.pad('slow',4,'Dm:4 Gm:2 Dm:2 A7:2 Dm:2 A7:2.2',4,50,69,60); C.seq('cello',4,'D2:4 | G2:2 D2 | A2:2 D2 | A2:2.2',74,0,1.0)
    C.seq('cel',11,'A5:.5 D6 F6',56); C.seq('cel',7.5,'D6:.5',44); C.ns('oboe',s_(5.55),.5,'Eb5',60); C.gliss('harp',s_(6.9),s_(7.36),'A3','D6',(2,4,6,7,9,11,1),58,80)
    for p,n,v in (('slow',['D3','A3','D4','F#4'],80),('horn',['F#3','A3'],66),('flute',['D6'],72),('glock',['D6','A6'],50),('cello',['D2'],80)): C.ns(p,s_(7.35),.55,n,v)
    C.ns('slow',s_(7.95),1.5,['D3','F3'],42); looks(C,'cel',66,24,.3); looks(C,'pizz',58,0); C.gliss('harp',s_(9.98),s_(10.4),'D3','D6',(2,4,6,7,9,11,1),60,82)
    for p,n,v in (('slow',['D3','A3','D4','F#4','A4'],84),('horn',['D4','F#4'],72),('cello',['D2'],84)): C.ns(p,s_(9.98),1.5,n,v)
    run(C,'flute',80,12); run(C,'harp',78); run(C,'glock.h',56,12); [C.ns('pizz',s_(t),.2,n,84) for t,n in ((10.75,'D2'),(11.25,'A2'),(11.0,['F#3','A3','D4']),(11.5,['G3','A3','C#4']))]
    for p,n,v in (('str',['D4','F#4','A4','D5'],84),('pizz',['D2','D3'],90),('glock',['D6','D7'],56),('harp',['D3','A3','D4','F#4','A4','D5'],84),('flute',['D6'],80)): C.ns(p,s_(11.75),.35,n,v)
    return C,(1.9,2.6,.9)
def hose():
    C=Cue('hose',0,120,.66); X=lambda p,t,d,n,v=86:C.ns(p,s_(t),d,n,v)
    for p,n in (('brass',['D4','F4','A4','B4']),('honky',['D2','D3','F3','A3','B3']),('tuba',['D2']),('banjo',['A3','D4','F4'])): C.n(p,0,.35,n,96)
    C.n('drum',0,.5,49,74); C.n('brass',1.5,.14,['C#4','E4','G4','Bb4'],80); C.n('brass',2,.3,['C#4','E4','G4','A4'],92); C.n('tuba',2,.3,'A1',86); [C.n('clar',2.4+.2*i,.18,n,74+2*i) for i,n in enumerate('E4 F4 F#4 G4 G#4 A4 B4 C#5'.split())]; [C.n('drum',2.5+.25*i,.06,38,40+6*i) for i in range(6)]
    J=['F4:1. A4:.5. A4. D5:1.> A4.','Bb4:1. G4:.5. G4. F4:1.> -','E4:.5. F4. G4:1. Bb4. A4.','A4:.5. B4. C#5:1> - -']; tune(C,'mute',90,0,(0,1,2,3),J); tune(C,'xyl.h',78,12); tune(C,'honky',80,12); tune(C,'honky',74,0); [C.seq('tuba',4+4*i,BAS[i],88,12) for i in range(4)]; [C.seq('honky.h',4+4*i,BAS[i],80,0) for i in range(4)]; chords(C,'honky.c',53,69,80,4)
    BJ={'Dm':['A3','D4','F4'],'Gm':['G3','D4','Bb4'],'A7':['G3','C#4','E4']}
    for i in range(4):
        for k in range(4):
            c=CS[i][k//2]
            if c and not(i==3 and k>1): C.n('banjo',4+4*i+k,.16,BJ[c],78 if k%2 else 62)
    for b in range(4,19):
        C.n('drum',b,.1,44,56 if b%2 else 30); C.n('drum',b,.08,76 if b%2 else 77,58); C.n('drum',b+.5,.08,76,38); C.n('drum',b,.2,36,46) if b%2==0 else 0
    # the saxophone section and a swinging ride cymbal: that is what makes it a dance band
    C.pad('sax',4,'Dm:1.8 -:.2 Dm:1.8 -:.2 Gm:1.8 -:.2 Dm:1.8 -:.2 A7:1.8 -:.2 Dm:1.8 -:.2 A7:1.8',2,57,72,80,3,.98); C.seq('tsax',4,'D3:1.8 -:.2 F3:1.8 -:.2 G3:1.8 -:.2 F3:1.8 -:.2 E3:1.8 -:.2 F3:1.8 -:.2 E3:1.8',78)
    for b in range(4,18): C.n('drum',b,.2,51,50 if b%2==0 else 62); C.n('drum',b+.5,.2,51,40) if b%2 else 0
    C.seq('clar',10,'- A5:.33. F5. D5.',78); C.seq('clar',6,'D5:.33. F5. A5. D6:.8',58); C.seq('clar',14.5,'E5:.25. F5. G5. A5. Bb5:.5 A5.',56)
    for i,n in enumerate(('E3','Eb3','D3','C#3')): X('tbn',5.56+.13*i,.16,n,92-4*i)
    for p,n in (('brass',['D4','F#4','A4','B4']),('honky',['D2','D3','F#3','A3','D4']),('tuba',['D2']),('xyl',['D5','D6']),('banjo',['A3','D4','F#4']),('sax',['F#4','A4','D5'])): X(p,7.35,.2,n,98)
    X('drum',7.35,.4,55,80); looks(C,'mute',88,12); looks(C,'xyl',70,24); looks(C,'tuba',76,-12); [X('drum',t,.08,77,40) for t in (7.75,8.25,8.75,9.25)]
    for t,v in ((9.98,84),(10.25,100)):
        for p,n in (('brass',['D4','F#4','A4','B4']),('mute',['D5']),('honky',['D3','F#3','A3','D4']),('banjo',['A3','D4','F#4']),('sax',['F#4','A4','D5'])): X(p,t,.12 if t<10 else .28,n,v)
    X('drum',10.25,.3,55,70); run(C,'xyl',90,12); run(C,'honky',90); run(C,'clar',80); oom(C,'tuba','honky.c',90); oom(C,'honky.h','banjo',86,('A3 D4 F#4','G3 C#4 E4')); [X('drum',10.583+i/12,.05,38,40+3*i) for i in range(14)]; [X('drum',10.583+i/6,.07,76 if i%2 else 77,72) for i in range(7)]
    for p,n in (('brass',['D4','F#4','A4','B4']),('honky',['D1','D2','D4','F#4','A4','D5']),('tuba',['D2']),('xyl',['D6']),('clar',['D6'])): X(p,11.75,.14,n,102)
    X('drum',11.75,.2,55,92); X('drum',11.75,.2,36,90); return C,(.35,.6,.30)
# ------------------------------------------------------------------ effects: (scene time, sound, loudness 0..1, pan)
EV=json.loads(subprocess.run(['node','-e',"const C=require('"+HERE+"/src/chor.js');console.log(JSON.stringify(C.EV))"],capture_output=True,text=True).stdout)
WALK=[t for t,r in EV['steps'] if not r]; RUN=[t for t,r in EV['steps'] if r]; vox=lambda f,**k:sfx.vox(f,**k)
squish=lambda k:env(bp(nz(.13),260,1500)*np.sin(np.pi*tt(.13)/.13)**.6*(1+.8*np.sin(2*np.pi*(34+7*(k%3))*tt(.13))),.008,.04)
def whistle(f0,f1,d,vib=0): t=tt(d); f=f0*(f1/f0)**(t/d)*(1+vib*np.sin(2*np.pi*7*t)); p=2*np.pi*np.cumsum(f)/SR; return env(np.sin(p)+.12*np.sin(2*p)+.05*bp(nz(d),f0*.8,f1*3 if f1>f0 else f0*3),.03,.06)
TICKS=[(.75+i,mk(1059,.09 if i%2==0 else .58,.19 if i%2==0 else .68),.10,.15) for i in range(11)]
def fx(style):
    o=[]; a=lambda t,x,v=.5,p=-.25:o.append((t,np.asarray(x,float),v,p)); o+=[k for k in TICKS] if style!='paper' else []
    if style=='clay':
        [a(t,nm(seq((0,lp(step(.95+.05*(k%2)),2600)),(.01,squish(k)*.5))),.40) for k,t in enumerate(WALK)]; [a(t,nm(seq((0,lp(step(1.25),3200)),(0,squish(k)*.4))),.42,-.1+.1*k) for k,t in enumerate(RUN)]
        [a(t,mk(1461,.03,.6,1.35,fo=.2),.16,.1) for t in EV['swing']]; a(.9,tree(.9,1,14,7,3000,9000),.16,.1); a(EV['shock'],mk(968,0,.9,1.04,fo=.2),.30,-.2); a(EV['grab'],sfx.make('grab'),.5,.05); a(EV['lift'],mk(2183,.01,.5,1.3),.32,.1); a(EV['lift']+.02,squish(1),.3,.05)
        [a(t,squish(k+4),.22,0) for k,t in enumerate(EV['look'])]; a(EV['huff'],vox('hmph'),.34,-.6); a(EV['spring'],sfx.make('sproing'),.62,.1); a(EV['go'],mk(1489,.38,1.25,1.25,fi=.05,fo=.3),.34,.2)
    if style=='paper':
        card=lambda r:mk(1104,.08,.4,r); [a(t,nm(seq((0,card(1.5+.12*(k%2))),(0,thud(150,.08)*.35))),.40) for k,t in enumerate(WALK)]; [a(t,card(1.9+.1*(k%2)),.40,-.1+.1*k) for k,t in enumerate(RUN)]
        [a(t,mk(1105,.2,.75,1.3),.26,.1) for t in EV['swing']]; a(.1,mk(1530,.1,.75,1.2),.22,0); a(EV['shock'],mk(968,0,.9,1.04,fo=.2),.26,-.2); a(EV['grab'],card(1.0),.5,.05); a(EV['lift'],mk(1530,.1,.75,1.35),.42,.1)
        [a(t,card(2.2),.2,0) for t in EV['look']]; a(EV['huff'],vox('hmph'),.32,-.6); a(EV['spring'],mk(736,0,1.2,1.15,fo=.3),.60,.1); a(EV['spring']+.05,card(1.3),.3,.1); a(EV['go'],mk(2383,0,1.0,1.4,fo=.3),.36,.2)
    if style=='water':
        [a(t,sfx.step((.82,.76)[k%2],.8),.26) for k,t in enumerate(WALK)]; [a(t,mk(837,.1,.2,1.7+.1*(k%2)),.34,-.1+.1*k) for k,t in enumerate(RUN)]
        [a(t,sfx.make('brush'),.20,.1) for t in EV['swing']]; a(.0,mk(1789,1,6.5,fi=.6,fo=1.4),.10,.3); a(6.,mk(1789,5,10.8,fi=.6,fo=1.4),.09,.3); a(.9,tree(1.2,1,20,5,2600,8600),.16,.1); a(EV['shock'],mk(965,0,.9,1.04,fo=.2),.26,-.2); a(EV['grab'],sfx.make('grab'),.34,.05); a(EV['lift'],mk(2183,.01,.5,1.5),.26,.1)
        [a(t,mk(3179,.02,.6,1.3+.1*k,fo=.3),.14,.1*k) for k,t in enumerate(EV['look'])]; a(EV['huff'],vox('hmph'),.32,-.6); a(EV['spring'],mk(736,0,1.2,1.05,fo=.3),.52,.1); a(EV['go'],sfx.make('brush'),.34,.2); a(10.5,mk(1489,.38,1.25,1.25,fi=.05,fo=.3),.24,.2)
    if style=='hose':
        [a(t,nm(seq((0,sfx.sq(k,1.15)*.5),(0,step(1.05)))),.36) for k,t in enumerate(WALK)]; [a(t,step(1.35),.42) for t in RUN]; a(.9,tree(.8,1,14,7,2200,5000),.2); a(2.06,puff(.3,300,2400),.34); [a(t,mk(1993,0,.35,1.2,fo=.1),.20) for t in (2.25,2.75,3.25)]
        for t in (3.0,4.0,5.0): a(t,whistle(420,640,.42,.02),.10); a(t+.5,whistle(900,520,.40,.03),.09)
        a(5.46,mk(931,0,1.2,1.2,fo=.6),.34); a(5.6,whistle(900,240,.24),.30); a(5.82,nm(seq((0,mk(2856,.03,.5,1.1)),(0,thud(110,.2)))),.5); a(EV['grab'],sfx.make('grab'),.46); a(EV['lift'],mk(2183,.01,.5,1.2),.36); [a(t,seq((0,bell(2093,.2,18)),(.09,bell(1760,.2,18))),.18) for t in EV['look']]
        [a(t,env(bp(nz(.24),1500,4200)*(1+.5*np.sin(2*np.pi*1900*tt(.24))),.02,.12)+.4*whistle(1500,1560,.24),.32) for t in (8.75,9.25)]; a(EV['spring'],sfx.make('sproing'),.62); a(9.52,mk(931,0,1.0,1.5,fo=.5),.26); a(9.62,mk(931,0,1.0,1.7,fo=.5),.2); a(10.36,whistle(420,2600,.3),.42); a(EV['go'],mk(1489,.38,1.25,1.4,fi=.05,fo=.3),.4)
    return o
def cardfx(style):   # the little sound of the title appearing
    return {'clay':[(.12+.14*i,nm(seq((0,squish(i)),(0,thud(150+20*i,.12)*.8))),.42,-.3+.15*i) for i in range(5)],'paper':[(.1+.09*i,mk(1104,.08,.4,1.3+.08*i),.36,-.3+.12*i) for i in range(6)],'water':[(.05,sfx.make('brush'),.34,-.2),(.4,mk(3179,.02,.8,1.2,fo=.4),.26,.2),(.75,sfx.make('brush'),.24,.1)],'hose':[(.0,mk(2579,0,.2),.3,0),(.04,rcym(.2,.2)[:,0],.15,0)]}[style]
# ------------------------------------------------------------------ mixing
def loud(x,w=.3): k=kw(np.pad(x,(0,max(0,int(w*SR)-len(x))))); return -.691+10*np.log10(uniform_filter1d(k**2,int(w*SR),mode='constant').max()+1e-12)
def pan(x,p): q=(p+1)*np.pi/4; return np.stack([x*np.cos(q),x*np.sin(q)],1)*2**.5
def put(o,x,t):
    i=int(t*SR); x=x[max(0,-i):]; i=max(0,i); m=min(len(x),len(o)-i)
    if m>0: o[i:i+m]+=x[:m]
def music(style):
    C,(rt,d,wet)=globals()[style](); dry,send=C.play(None); I=ir(rt,d,3,.012 if rt<1 else .02,5200); y=dry.copy()
    for c in (0,1): y[:,c]+=fftconvolve(send[:,c],I[:,c])[:len(y)]*wet
    n=int((PART+1.4)*SR); o=np.zeros((n,2)); put(o,y,.25-.5); o*=10**((-19.5-lufs(o[:int(PART*SR)]))/20); return o,C.info
def effects(style):
    n=int((PART+1.4)*SR); o=np.zeros((n,2)); sd=np.zeros((n,2))
    for t,x,v,p in [(t+CD,x,v,p) for t,x,v,p in fx(style)]+cardfx(style):
        x=x*10**((-13+20*np.log10(v)-loud(x))/20); pk=np.abs(x).max(); x=x*min(1,.6*v**.5/pk); y=pan(x,p); put(o,y,t); put(sd,y,t)
    H=ir(.5,.8,4,.008,5000); return o+np.stack([fftconvolve(sd[:,c],H[:,c])[:n] for c in (0,1)],1)*.09
def speak(text,speed=1.06):
    from voice import say
    f=os.path.join(HERE,'audio','.say_'+hashlib.md5((text+str(speed)).encode()).hexdigest()[:10])
    if not os.path.exists(f): pickle.dump(say(text,'af_heart',speed),open(f,'wb'))
    a,g=pickle.load(open(f,'rb')); return resample_poly(a,SR,24000),g
SAY={'clay':'One. Clay.','paper':'Two. Cut paper.','water':'Three. Watercolor.','hose':'Four. Nineteen-thirties cartoon.','grid':'So, which one is it?'}
def narr():
    v,r=sf.read('audio/voice.wav'); return resample_poly(v[int(4.6*r):int((4.6+10.45)*r)],SR,r)
def eq(v): v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v); return v+.16*sosfilt(butter(1,3800,'high',fs=SR,output='sos'),v)
def voicepart(style):
    n=int((PART+1.4)*SR); v=np.zeros(n); a,_=speak(SAY[style]); put(v,a,.14); put(v,narr(),CD); return eq(v)
def oldfilm(x,lo=170,hi=4300,drive=2.2,o=4):   # mono, narrow, a bit crushed, a bit unsteady
    m=x.mean(1) if x.ndim==2 else x; m=sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),m); m=m+.5*sosfilt(butter(1,[900,2400],'band',fs=SR,output='sos'),m); s=np.sqrt(np.mean(m**2))+1e-9; m=np.tanh(m/s*.22*drive)/(.22*drive)*s*1.05
    t=np.arange(len(m))/SR; w=.0016/(2*np.pi*.55)*np.sin(2*np.pi*.55*t)+.0005/(2*np.pi*6.8)*np.sin(2*np.pi*6.8*t); m=np.interp(t+w,t,m); return np.stack([m,m],1)
def crackle(n):
    r=np.random.default_rng(5); x=np.zeros(n); k=r.integers(0,n,int(n/SR*22)); x[k]+=r.normal(0,1,len(k))*r.random(len(k))**3; k=r.integers(0,n,int(n/SR*1.6)); x[k]+=r.choice([-1,1],len(k))*(1.5+2*r.random(len(k))); x=sosfilt(butter(1,[900,6000],'band',fs=SR,output='sos'),x)*.09; h=sosfilt(butter(1,[400,5200],'band',fs=SR,output='sos'),r.normal(0,1,n)); h=h/h.std()*10**(-50/20); t=np.arange(n)/SR; return x+h*(1+.35*np.sin(2*np.pi*1.8*t))
def duck(v,depth,at=.10,rel=.30):
    e=uniform_filter1d(np.abs(v),int(.05*SR)); on=(e>e.max()*.05).astype(float); from_=np.maximum.accumulate; g=np.zeros(len(v)//48+1); q=on[::48]; s=0.
    ahead=int(.09*1000)
    q=np.concatenate([q[ahead:],np.zeros(ahead)]); ka,kr=1-np.exp(-1/(at*1000/2.2)),1-np.exp(-1/(rel*1000/2.2)); hold=0
    for i,u in enumerate(q):
        hold=320 if u else max(0,hold-1); u=1. if hold else 0.; s+=(u-s)*(ka if u>s else kr); g[i]=s
    return 10**(-depth*np.interp(np.arange(len(v)),np.arange(len(g))*48,g)/20)[:,None]
def tp(x): return max(np.abs(resample_poly(x[:,c],4,1)).max() for c in (0,1))
def limit(x,c):
    from mix_limit import limit as L; return L(x,c)
def part(style):
    m,info=music(style); f=effects(style); v=voicepart(style); V=v*10**((-17-lufs(v))/20)
    m=m*duck(V,8.5); f=f*duck(V,3.5); V2=np.stack([V,V],1)
    if style=='hose': m=oldfilm(m,160,4800,1.5); m*=10**((-22.8-lufs(m[:int(PART*SR)]))/20); f=oldfilm(f,170,4600,1.6); V2=oldfilm(V,190,5600,1.3,2); V2*=10**((-17-lufs(V2[:int(PART*SR)]))/20); z=crackle(len(m)); m=m+np.stack([z,z],1)
    return style,m,f,V2,info
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    N=int((4*PART+GRID+HOLD)*SR); out=np.zeros((N+SR*2,2)); R={}; st={k:np.zeros((N+SR*2,2)) for k in('music','sfx','voice')}
    for s in STY: R[s]=part(s)[1:]
    for i,s in enumerate(STY):
        m,f,v,info=R[s]; y=m+f+v; g=10**((-16-lufs(y[:int(PART*SR)]))/20); print(s,'gain',round(20*np.log10(g),1),'music',round(lufs(m[:int(PART*SR)]),1),'sfx',round(lufs(f[:int(PART*SR)]),1),{k:float(q) for k,q in info.items()}); 
        for k,x in (('music',m),('sfx',f),('voice',v)): put(st[k],x*g,i*PART); 
    # all four at once, in step: four bands in one key, one narrator, everybody's effects; then the question
    t0=CD+GRID0; k0=int(t0*SR); g0=4*PART; q=np.zeros(N+SR*2); n1=narr()[int(GRID0*SR):]; put(q,eq(n1),g0); w,_=speak(SAY['grid']); put(q,eq(w),g0+GRID+.62); q*=10**((-17-lufs(q))/20)
    F=lambda x:x[k0:]*np.minimum(1,np.arange(len(x)-k0)/(.02*SR))[:,None]
    M=[music(s)[0] for s in STY]; B=sum(F(m) for m in M[:3])*.62+F(oldfilm(M[3],170,4600,1.6))*.55; X=np.zeros_like(out); put(X,B,g0)
    C=Cue('question',0,120,.5); [C.ns(p,.5*k*.6,.4,n,76+4*k) for p in('mar','pizz','kal') for k,n in enumerate(('A4','C#5','E5'))]; dry,send=C.play(None); dry*=10**((-24-lufs(dry))/20); put(X,dry,g0+GRID+1.95-.5)
    X=X*duck(q,7); X*=10**((-20.5-lufs(X[int(g0*SR):int((g0+GRID)*SR)]))/20); put(st['music'],X[int(g0*SR):],g0); E=sum(F(effects(s)) for s in STY)*.55; put(st['sfx'],E,g0)
    for i,f in enumerate((330,392,440,523)): u=pop(f); u=u/np.abs(u).max()*.20; r=.35+.3*(i%2); put(st['sfx'],np.stack([u*(1-r)*2,u*r*2],1),g0+GRID+.04+.15*i)   # the four names
    put(st['voice'],np.stack([q,q],1)[int(g0*SR):],g0)
    x=sum(st.values()); x[-SR*2-int(.5*SR):-SR*2]*=np.linspace(1,0,int(.5*SR))[:,None]; x=x[:N]
    for _ in range(3): x=limit(x*10**((-16-lufs(x))/20),10**(-1.9/20))
    print('reel',round(len(x)/SR,2),'s',round(lufs(x),2),'LUFS',round(20*np.log10(tp(x)),2),'dBTP'); sf.write(HERE+'/audio/reel.wav',x.astype(np.float32),SR,subtype='PCM_24')
    for k,y in st.items(): sf.write(f'{HERE}/audio/stem_{k}.wav',y[:N].astype(np.float32),SR)
