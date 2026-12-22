"""The score. One tune runs through the whole film: Otto's carousel waltz. The thief sneaks to it in a minor key, the title breaks it, Otto hums it,
and it always stops one note short, until the sunrise. Mom's answering-machine theme fits on top of it, and only does so at the very end."""
import json,sys,numpy as np,soundfile as sf
from band import *
T=json.load(open('src/timeline.json')); S={s['name']:s['t0'] for s in T['scenes']}; DUR=T['dur']; CU=[]
def cue(name,sc,t,bpm=100,**k): C=Cue(name,S[sc]+t,bpm,**k); C.sc=S[sc]; C.off=t; CU.append(C); return C
class At:  # place notes by scene-local seconds
    def __init__(s,C): s.C=C
    def __call__(s,p,t,d,n,v=80): s.C.ns(p,t-s.C.off,d,n,v)
A=['A4:2 C5:1','F5:2 C5:1','D5:2 Bb4:1','A4:3','G4:1 A4 Bb4','D5:2 C5:1','C5:1 D5 E5','F5:3']; ACH='F F Bb F Gm C7 C7 F'.split()
B=['F5:2 D5:1','E5:2 C5:1','D5:2 Bb4:1','C5:3','Bb4:1 C5 D5','G5:2 E5:1','E5:1 G5 E5','F5:3']; BCH='Dm Am Bb F Gm C7 C7 F'.split()
M=['F4:2 G4:1','A4:3','Bb4:2 F4:1','C5:3','Bb4:2 A4:1','G4:3','E4:1 F4 G4','F4:3']; MCH='F Dm7 Bbmaj7 F/A Gm7 C7sus4 C7 F'.split()
J=' '.join
# ------------------------------------------------------------------ building blocks
def hats(C,b,n,v=46):
    for i in range(int(n)): C.n('drum',b+i,.2,42 if i%2 else 44,v-(8 if i%2==0 else 0)); C.n('drum',b+i+.5,.15,42,v-16)
def sneak(C,b=0,bars=(0,1,2,3),tr=0,full=1,v=82):
    mel=['F4:1. A4. D5. A4.','Bb4:1. G4. F4. -','E4:.5. F4. G4:1. Bb4. A4.','A4:.5. B4. C#5:1> - -']; bas=['D2:1. - A1. -','G1:1. - D2. -','A1:1. C#2. G1. F1.','A1:1. E2. A1. -']; cs=[('Dm','Dm'),('Gm','Dm'),('A7','Dm'),(None,None)]
    for i in bars:
        C.seq('pizz',b,mel[i],v,tr); C.seq('bass',b,bas[i],v,tr)
        if full: C.seq('clar.h',b,mel[i],v-14,tr); C.seq('xyl.h',b,mel[i],v-20,tr+12)
        for k,c in enumerate(cs[i]):
            if c: r,pc,bs=ch(c); vo=voice([(q+tr)%12 for q in pc],52,66,C.prev.get('pizz.c'),3); C.prev['pizz.c']=vo; C.n('pizz.c',b+1+2*k,.3,vo,62)
        if full: hats(C,b,4 if i<3 else 2)
        b+=4
    return b
def dot(C,b=0,bars=(0,1,2,3),minor=0,p='bsn',tr=0,v=86,snare=1,cp='pizz.c'):
    mel=(['F3:1. C3. F3:.5 G3 A3:1.','Bb3:1 A3:.5 G3 F3:1. -','D3:1. G3. Bb3:.5 A3 G3:1.','C4:1. C3. F3. -'],['D3:1. A2. D3:.5 E3 F3:1.','G3:1 F3:.5 E3 D3:1. -','Bb2:1. E3. G3:.5 F3 E3:1.','A3:1. A2. D3. -'])[minor]
    cs=(['F F','Bb F','Gm Gm','C7 F'],['Dm Dm','Gm Dm','Gm A7','A7 Dm'])[minor]
    for i in bars:
        C.seq(p,b,mel[i],v,tr); C.oom(b,cs[i],2,'bass',cp,54,68,72)
        if snare:
            for k in range(4): C.n('drum',b+k,.1,38,34 if k%2==0 else 50); C.n('drum',b+k+.5,.1,38,26); C.n('drum',b+k+.75,.1,38,22) if k%2 else 0
        b+=4
    return b
def organ(C,b,bars,sec='A',v=88,perc=1,skip=(),low=1):
    X,H=(A,ACH) if sec=='A' else (B,BCH)
    for i in bars:
        C.seq('accord',b,X[i],v,0,.9); C.seq('rec.h',b,X[i],v,12,.88); C.seq('calli.h',b,X[i],v-10,0,.9); C.seq('picc.x',b,X[i],v-12,12,.8)
        C.waltz(b,H[i],'tuba' if low else 'bass','reed.c',55,70,72,2,3,leg=.36)
        r,pc,bs=ch(H[i]); up=[p for p in range(77,94) if p%12 in pc]
        for k in range(3): C.n('glock.x',b+k+.5,.4,up[(k+i)%len(up)],54)
        if perc: C.n('drum',b,.3,36,64); C.n('drum',b+1,.12,42,46); C.n('drum',b+2,.12,42,40); C.n('drum',b+2.5,.12,42,28); C.n('drum',b+1,.3,81,30)
        b+=3
    return b
def piano(C,b,bars,v=62,lh=1,soft=0,p='piano',ch_=None):
    for i in bars:
        C.seq(p,b,M[i],v,0,1.0)
        if lh: C.arp('piano.c' if p=='piano' else 'harp',b,(ch_ or MCH)[i],'0 2 3 4 3 2',.5,36,v-16,2.2)
        b+=3
    return b
def tutti(C,b,bars,sec='A',v=100,counter=1,oc=1,big=(0,4)):
    X,H=(A,ACH) if sec=='A' else (B,BCH); cm=['F3:2 G3:1','A3:3','Bb3:2 F3:1','C4:3','Bb3:3','G3:3','E3:1 F3 G3','A3:3'] if sec=='A' else ['A3:3','C4:3','F4:2 D4:1','C4:3','D4:3','Bb3:2 C4:1','Bb3:3','A3:3']
    for k,i in enumerate(bars):
        c=H[i]; r,pc,bs=ch(c); w=v+(8 if i in big else 0)
        C.seq('str',b,X[i],w,0,1.02); C.seq('str.h',b,X[i],w,12,1.02) if oc else 0; C.seq('tpt.h',b,X[i],w-12,0,.95); C.seq('flute.h',b,X[i],w-8,12,.96); C.seq('accord.h',b,X[i],w-10,0,.9); C.seq('rec.x',b,X[i],w-10,12,.9); C.seq('glock.x',b,X[i],w-22,12,.5)
        if counter: C.seq('horn',b,cm[i],w,0,1.0); C.seq('cello',b,cm[i],w,0,1.0)
        C.pad('strlo.c',b,[c],3,50,66,w-24,3); C.pad('choir',b,[c],3,60,76,w-26,3)
        lo=24+bs if 24+bs>=28 else 36+bs; f=lo+12
        for p,q in (('contra',f),('tuba.h',f)): C.n(p,b,2.7,q,w-10)
        C.n('timp',b,.8,f+(0 if f>=40 else 12),w-16); C.arp('harp',b,c,'0 2 4 6 5 3',.5,41,w-30)
        C.n('orch',b,.5,36,w-14); C.n('orch',b+1,.4,81,44); C.n('orch',b+2,.4,81,40)
        for u in (1,2): vo=voice(pc,57,70,C.prev.get('pizz.c'),3); C.prev['pizz.c']=vo; C.n('pizz.c',b+u,.35,vo,w-30)
        if i in big: C.n('orch',b,2.5,57 if k else 59,w-8)
        b+=3
    return b
def roll(C,p,t0,t1,n,v0,v1,r=.062):
    t=t0
    while t<t1: u=(t-t0)/(t1-t0); C.ns(p,t,.12,n,v0+(v1-v0)*u); t+=r
def up(C,p,t,step,notes,v=74,d=.3):
    for i,n in enumerate(notes.split()): C.ns(p,t+i*step,d,n,v+i*2)
# ------------------------------------------------------------------ 1 the toaster
C=cue('heist','heist',.35,120,swing=.6,fo=.2); X=At(C); sneak(C)
X('trem',8.4,3.0,['D3','A3'],50); X('trem',9.7,1.7,['Ab3'],52); C.swell('trem',(8.0,30),(10.9,105),(11.02,0))
up(C,'hpsi',8.95,.1,'A5 G5 F5 E5',76,.1); X('hpsi',9.36,.7,['D4','F4','A4','D5'],80)
for i,n in enumerate(['D3','Eb3','E3','F3','F#3','G3']): X('pizz',9.0+.42*i,.2,n,58+7*i); X('bass',9.0+.42*i,.2,nn(n)-12,58+7*i)
X('pizz',11.4,.25,['D3','A3','D4'],108); X('bass',11.4,.3,'D2',108); X('timp',11.4,.5,'D2',92)
for t,n in ((12.86,'D3'),(13.08,'A2'),(13.3,'D2')): X('bsn',t,.13,n,90); X('pizz',t,.13,nn(n)+12,72)
X('mute',14.86,.16,'G#3',88); X('mute',15.08,.42,'G3',92); X('bsn',14.86,.14,'B2',70); X('bsn',15.08,.4,'Bb2',74)
C=cue('title','title',.35,200,fo=.4,lv=1); X=At(C); C.level['mbox']=-20; C.rit(6,9,.86)
C.seq('mbox',0,'A5:2 C6:1 F6:2 C6:1 C6:1 D6 E6',86); C.seq('mbox.h',0,'F4:1 A4 C5 F4 A4 C5 E4 G4 Bb4',62); C.seq('cel.h',0,'A4:2 C5:1 F5:2 C5:1 C5:1 D5 E5',60)
for t,n in ((4.52,'D3'),(4.74,'A2'),(4.96,'D2')): X('pizz',t,.14,nn(n)+12,80); X('bsn',t,.12,n,74)
# ------------------------------------------------------------------ 2 Thimble and Dot
C=cue('town','town',.05,112,fo=.3); X=At(C)
C.seq('flute',0,'C5:1.5 D5:.5 C5:1 A4 Bb4:1.5 C5:.5 A4:1.7',84); C.seq('clar.h',0,'A4:1.5 Bb4:.5 A4:1 F4 G4:1.5 A4:.5 F4:1.7',70); C.oom(0,'F F Bb F',2,'bass','pizz.c',54,69); C.arp('harp',0,'F F Bb F','0 2 4 5',.5,53,50); up(C,'glock.x',.1,.134,'F6 A6 C7',50); up(C,'glock.x',2.4,.134,'D7 Bb6 F6',46)
C.seq('bsn',8.55,'F3:.5. C3:.5. F3:.5 G3 A3:1.1',90); C.seq('pizz',8.55,'F4:.5. C4:.5. F4:.5. G4. A4+C5:1.',66)
C=cue('march1','town',5.72,127.4,fo=.12); dot(C,0,(0,1)); C.seq('picc.x',4,'F5:.5 E5 D5 C5 A5:1. -',60); C.seq('clar.h',0,'A3:1. - A3. C4. D4:1. - C4. -',66)
C=cue('warn','town',13.2,120,fo=.2); X=At(C); up(C,'pizz',13.28,.14,'C5 A4 F4 C4',78,.12); X('bsn',13.92,.2,'F2',92); X('pizz',13.92,.2,['F3','A3'],80)
C=cue('ring','town',15.6,100,fo=.05,lv=-2); X=At(C); X('trem',15.7,2.15,['G3','D4','A4'],70); C.swell('trem',(0,18),(2.1,118),(2.22,0)); roll(C,'timp',1.2,2.2,'G2',20,70)
C=cue('car1','town',22.2,164,fo=.05); X=At(C)
def chase(C,b,n):
    ml=['C5:.5. F5. A5. F5. G5. E5. C5. E5.','F5:.5. A5. C6. A5. Bb5. G5. E5. C5.','D5:.5. F5. Bb5. F5. C5. F5. A5. F5.','Bb4:.5. D5. G5. E5. F5:1. F4:1.']; hs=['F C7','F C7','Bb F','C7 F']
    for i in range(n):
        C.seq('xyl',b,ml[i%4],84); C.seq('pizz',b,ml[i%4],80); C.oom(b,hs[i%4],2,'bass','accord.c',55,69,78); C.seq('tuba.h',b,'F2:1. C2. C2. G2.' if i%4<2 else 'Bb1:1. F2. C2. F2.',74)
        for k in range(4): C.n('drum',b+k,.1,38,46 if k%2 else 32); C.n('drum',b+k+.5,.1,38,34); C.n('drum',b+k,.1,36,60) if k%2==0 else 0
        b+=4
    return b
chase(C,0,1); C.n('pizz',4,.3,['F3','C4'],70); C.slowdown(1.12,1.75)
C=cue('car2','town',24.55,164,fo=.12); X=At(C); chase(C,0,2); X('pizz',27.5,.2,['F3','A3','C4'],100); X('tuba',27.5,.25,'F2',96); X('xyl',27.5,.2,'F5',96)
# ------------------------------------------------------------------ 3 six years of bread
C=cue('crumb','crumb',.1,88,fo=.3); X=At(C); C.arp('harp',0,'F Dm Bb','0 2 4 5 4 2 4 2',.5,48,56); C.seq('clar',0,'-:1 A4:.5 Bb4 C5:1.5 -:.5 -:.5 D5 C5 A4 F4:1.5 -:.5 Bb4:1 A4:.5 G4 F4:1.4 -:.6',64); C.pad('slow',4,'Dm Bb',4,55,70,46)
C.arp('harp',12,'Gm C7','0 2 4 5',.5,48,54); C.seq('violin',11.65,'D5:1.4~ C5:.5~ Bb4:.9~ A4:.5~ G4:1.2',78,0,1.05); C.pad('slow',11.65,'Gm:2 C7:1.9',4,53,69,54); X('bsn',12.42,.13,'C3',72); X('bsn',12.6,.2,'F2',76)
C=cue('sign','sign',1.95,126,fo=.1); X=At(C); C.seq('flute',0,'C5:.5 D5 C5. A4. F5:1 C5:1. A5:.5 G5 F5. D5. C5:.8',84); C.seq('clar.h',0,'A4:.5 Bb4 A4. F4. A4:1 A4:1. C5:.5 Bb4 A4. F4. E4:.8',70); C.oom(0,'F F Bb C7',2 if 0 else 1.5,'bass','pizz.c',54,69,72,off=.75)
for i in range(7): X('tbn',5.33+.045*i,.06,53-i,86)
X('tuba',5.66,.4,'F1',98); X('timp',5.66,.5,'F2',84)
# ------------------------------------------------------------------ 4 it came back
C=cue('ribbon','back',.5,96,fo=.2); X=At(C); C.seq('flute',0,'A4:.5 C5 F5:1.5 E5:.5 D5:1.2 C5:1.4',72); C.arp('harp',0,'F Bb C7sus4','0 2 4 5',.5,53,52); C.pad('slow',2,'Bb C7sus4 C7',2,57,72,54); C.swell('slow',(1.2,50),(4.0,120),(4.1,0)); up(C,'glock.x',2.95,.11,'C7 E7 G7',52)
C=cue('toast','back',4.6,92,fo=.8,lv=2); X=At(C); C.gliss('harp',.0,.8,'C4','C7',(0,2,5,7,9),70)
for p,lo,hi,n,v in (('choir',60,79,4,104),('str',60,79,4,92),('strlo',48,62,3,84),('horn',50,65,3,84)):
    for t,d,c in ((0,1.25,'F'),(1.25,.62,'Bb/F'),(1.87,1.5,'F')): r,pc,bs=ch(c); vo=voice(pc,lo,hi,C.prev.get(p),n if p!='choir' else 3); C.prev[p]=vo; C.ns(p,t,d,vo,v)
C.level.update({'choir':-19,'str':-24}); C.ns('contra',0,3.3,'F2',84); C.ns('timp',0,.8,'F2',80); C.ns('orch',0,2.4,57,66); X('clar',7.5,.5,'A4',58); X('clar',8.0,.5,'G4',56); X('clar',8.5,.3,'F4',56); X('bsn',8.62,.25,'F2',80)
C=cue('look','back',9.75,104,fo=.3); X=At(C); C.seq('bsn',0,'F3:1. - C3. - D3. - A2. -',78); C.seq('pizz',0,'- C4+F4:1. - A3+C4:1. - F3+A3:1. - E3+A3:1.',58); X('trem',12.6,1.9,['A4','C5'],44); X('trem',13.5,1.0,['E5'],42); C.swell('trem',(2.8,20),(4.6,96),(4.75,0))
for i,(t,n) in enumerate(((14.47,'A5'),(14.86,'C6'),(15.25,'F6'))): X('cel',t,1.4,n,84); X('mbox.h',t,1.2,n,66)
X('slow',14.47,2.0,['F3','C4','F4','A4'],54); X('harp',14.47,1.6,'F3',60); C.seq('bsn',C.b(17.5-9.75),'C3:.4. C3. F3:1',84); C.seq('pizz',C.b(17.5-9.75),'C4:.4. C4. F3+A3:1.',68)
# ------------------------------------------------------------------ 5 the spree
def bright(C,X,t,tr=0): up(C,'glock',t,.075,J(['F5','A5','C6','F6','A6']),66); up(C,'harp',t,.06,'F4 A4 C5 F5 A5 C6',70); X('pizz',t,.2,['F3','C4','F4'],84); X('str',t,.7,['A4','C5','F5'],62)
C=cue('spree1','spree',.1,120,swing=.6,fo=.2); X=At(C); sneak(C,0,(0,1)); bright(C,X,4.17)
C=cue('cuck','spree',5.5,120,fo=.2); X=At(C)
for i,t in enumerate((5.58,5.93,6.2,6.44,6.65,6.84,7.02,7.19,7.34,7.49,7.63,7.77,7.9,8.02)): X('pizz',t,.1,[53+i,60+i],70+2*i); X('bsn',t,.08,41+i,68+2*i)
X('tuba',8.36,.3,'F1',94); X('timp',8.36,.4,'F2',84); X('pizz',8.36,.2,['F3','A3'],86)
C=cue('spree2','spree',9.72,120,swing=.6,fo=.2); X=At(C); sneak(C,0,(0,)); C.n('pizz',4,.3,['G3','Bb3'],80); C.n('bass',4,.3,'G1',80); bright(C,X,12.04); X('mute',15.86,.14,'B3',84); X('mute',16.04,.3,'Bb3',86)
C=cue('spree3','spree',16.4,120,swing=.6,fo=.15); X=At(C); C.seq('pizz',0,'F4:1. A4. D5. -',78); C.seq('bass',0,'D2:1. - A1. -',78); C.seq('clar.h',0,'F4:1. A4. D5. -',62); C.n('pizz.c',1,.3,['A3','D4','F4'],62); hats(C,0,3,40)
C=cue('olsen','spree',19.95,104,fo=.06,lv=-1); X=At(C); C.seq('oboe',0,'C5:.75 Bb4:.25 A4:.8',74); C.arp('harp',0,'F','0 2 4 5',.5,48,56)
C=cue('olsen2','spree',21.9,100,fo=.06,lv=-1); X=At(C); C.seq('oboe',0,'D5:.75 C5:.25 A4:1 Bb4:.5 A4 G4:.5 F4:.3',74); C.arp('harp',0,'Bb F/A','0 2 4 5',.5,48,56); C.pad('slow',0,'Bb:2 F/A:1.7',2,55,70,46)
C=cue('home','spree',25.89,60/.42,fo=.8,lv=1); X=At(C); C.seq('pizz',0,'A4:1. C5. F5. C5. D5:.5. Bb4. A4:1.',88); C.seq('clar.h',0,'A4:1. C5. F5. C5. D5:.5 Bb4 A4:1.',78); C.seq('tpt.x',0,'A4:1. C5. F5. C5. D5:.5 Bb4 A4:1.',70); C.oom(0,'F F Bb',2,'bass','accord.c',55,69,80)
for k in range(6): C.n('drum',k,.1,36 if k%2==0 else 38,66 if k%2==0 else 52); C.n('drum',k+.5,.1,42,40)
for t,n in ((28.43,'A5'),(28.85,'C6'),(29.27,'F6')): X('cel',t,1.6,n,84); X('mbox.h',t,1.4,n,62)
X('str',28.43,2.2,['F4','A4','C5'],62); X('strlo',28.43,2.2,['F2','C3'],60); X('harp',28.43,.8,'F3',60); X('pizz',30.3,.2,['F3','C4'],70)
C=cue('knowing','knowing',.4,100,fo=.4); X=At(C)
for p,n in (('trem',['G#3','B3','D4','F4','G#4']),('brass.h',['D3','G#3','B3']),('timp',['G#2'])): X(p,.56,.95,n,96)
C.swell('trem',(0,127),(.35,60),(1.3,0)); C.seq('pizz',C.b(2.25-.4),'D3:.75. F3. G#3. B3:1.2. D3:.75. F3. G#3.',72)
for t,n in zip((5.31,5.67,6.03,6.39,6.75),('D4','C4','Bb3','A3','F3')): X('pizz',t,.15,[nn(n),nn(n)-12],80); X('bsn',t,.12,nn(n)-12,74)
X('timp',7.72,.5,'D2',80); X('bass',7.72,.4,'D2',90); X('bsn',7.72,.3,'D2',84)
# ------------------------------------------------------------------ 6 the Mayor
C=cue('mayor','hall',.05,100,fo=.1); X=At(C); C.seq('tpt',0,'C4:.75. C4:.25. F4:1 C4:.5 F4 A4:1.2 -:.3 C5:.5 A4:.5',88); C.seq('tbn.h',0,'A3:.75. A3:.25. C4:1 A3:.5 C4 F4:1.2 -:.3 A4:.5 F4:.5',76); C.seq('tuba',0,'F2:1. C2. F2. C2. F2:.8.',84); C.slowdown(2.88,3.7)
for k in range(5):
    for u,v in ((0,54),(.25,30),(.5,38),(.75,30)): C.n('drum',k+u,.1,38,v)
C.n('orch',0,2,57,64)
C=cue('replies','hall',9.7,100,fo=.1); X=At(C)
for t,n in ((9.78,'D4'),(10.8,'E4'),(12.27,'F4'),(13.42,'G#4')): X('pizz',t,.2,[nn(n),nn(n)-12],82); X('bsn',t,.14,nn(n)-24,70)
X('trem',9.9,4.7,['D3','A3'],44); X('trem',12.3,2.3,['Bb3'],46); X('trem',13.5,1.1,['C#4'],50); C.swell('trem',(.2,20),(4.6,120),(4.88,0)); X('tuba',15.6,.18,'Bb1',84); X('tuba',15.82,.4,'A1',88)
# ------------------------------------------------------------------ 7 the witness
C=cue('witness','sketch',.25,92,fo=.7); X=At(C); C.add(.15,theremin([(0,'A4',.7),(1.0,'D5',.9),(1.9,'F5',1),(2.7,'E5',.9),(3.5,'C#5',.9),(4.3,'D5',.8)]),.8); X('trem',.3,4.6,['D3','A3'],52); X('trem',2.4,2.5,['F3'],50); C.swell('trem',(0,40),(2.8,96),(4.6,30))
for t in (1.7,2.5,3.3,4.1): X('timp',t,.5,'D2',74); X('contra',t,.35,'D2',80); X('pizz',t,.15,'D3',56)
for i,(t,c) in enumerate(((6.12,'Dm'),(7.26,'Ebm'),(8.89,'Dm'))):
    r,pc,bs=ch(c); lo=36+bs+(0 if bs>1 else 12); X('timp',t,.6,lo,84+8*i); X('contra',t,.5+i*.35,lo,92); X('trem',t,.6+i*.35,voice(pc,57,72,None,3),86+8*i); X('brass',t,.35+i*.4,[lo+12]+voice(pc,50,64,None,3),84+10*i)
X('orch',8.89,2,57,78); C.swell('trem',(5.8,110),(8.6,115),(9.9,0)); X('bsn',11.62,.13,'A2',84); X('bsn',11.84,.24,'D2',88); X('pizz',11.62,.13,'A3',66); X('pizz',11.84,.2,['D3','F3'],70)
# ------------------------------------------------------------------ 8 the trap
C=cue('trap','trap',.4,111,fo=.3); X=At(C); dot(C,0,(0,1,2,3),1); C.seq('clar.x',4,'-:2 A4:.5. F4. D4:1. -:2 -:2 C#4:.5. E4. C#4:.5. A3.',62)
C=cue('sleep','trap',9.4,100,fo=.8,lv=-1); X=At(C)
for t,n,d in ((9.55,'A5',.9),(10.7,'C6',.5),(11.72,'F6',1.0),(12.9,'C6',.5),(13.9,'D6',1.1),(15.25,'Bb5',.7),(16.35,'A5',2.0)): X('mbox',t,d+.6,n,70)
for t,c in ((9.55,['F4','A4']),(11.72,['F4','C5']),(13.9,['Bb3','F4']),(16.35,['F4','C5'])): X('cel.h',t,1.6,c,52); X('slow',t,2.2,[nn(q)-12 for q in c],36)
for t,n in ((17.76,'F3'),(18.46,'A3'),(19.16,'D4')): X('pizz',t,.2,n,84); X('clar',t,.18,n,64); X('bass',t,.2,nn(n)-12,70)
X('trem',17.9,2.1,['D3','G#3'],40); C.swell('trem',(8.2,10),(10.3,100),(10.55,0))
C=cue('morning','lamp',.1,96,fo=.5); X=At(C); C.seq('flute',0,'C5:1.5 D5:.5 C5:1 A4:1.4',66); C.arp('harp',0,'F Bb','0 2 4 5',.5,53,46); X('glock',3.3,.8,['F6','A6'],64); X('cel',3.3,1,['F5','A5','C6'],66)
for i in range(3): C.seq('cel',C.b(5.4+1.46*i-.1),A[i].replace(':2',':1.56').replace(':1 ',':.78 ').replace(':1',':.78') if 0 else A[i],0)  if 0 else None
for t,d,n in ((5.5,1.0,'A5'),(6.47,.5,'C6'),(6.95,1.0,'F6'),(7.92,.5,'C6'),(8.4,1.0,'D6'),(9.37,.5,'Bb5'),(9.85,1.6,'A5')): X('cel',t,d+.3,n,70); X('violin',t,d,nn(n)-12,52)
for t,d,c in ((5.5,1.45,'F'),(6.95,1.45,'F/A'),(8.4,1.45,'Bb'),(9.85,1.1,'F')): r,pc,bs=ch(c); vo=voice(pc,53,69,C.prev.get('slow'),3); C.prev['slow']=vo; X('slow',t,d+.05,vo,52); X('cello',t,d,36+bs+(12 if bs<2 else 0),50)
C=cue('desk0','lamp',11.0,100,fo=1.0,lv=-1); X=At(C); X('strlo',11.17,3.9,['D2','A2'],60); X('trem',11.17,3.9,['D3','F3'],44); X('trem',12.9,2.2,['G#3'],46); C.swell('trem',(0,15),(3.8,112),(4.05,0)); C.swell('strlo',(0,30),(3.8,115),(4.05,0)); X('piano',15.05,2.2,['D2','D3'],62); X('cello',15.05,2.0,'D3',52)
# ------------------------------------------------------------------ 9 the drawer
C=cue('fine','drawer',4.9,100,fo=.3); X=At(C); X('pizz',4.98,.15,'A3',66); X('pizz',5.24,.2,'D3',70); X('bsn',4.98,.12,'A2',60); X('bsn',5.24,.2,'D2',66)
C=cue('list','drawer',5.85,104,fo=.4,lv=-1); X=At(C); C.seq('clar',0,'D4:1. A3. D4:.5 E4 F4:1. G4:1 F4:.5 E4 D4:1.4',66); C.oom(0,'Dm Dm Gm Dm',2,'bass','pizz.c',54,67,64); X('bass',10.72,.4,'D2',72)
C=cue('mom1','drawer',11.9,84,fo=.12,lv=1); X=At(C); piano(C,0,(0,1,2,3),60); C.pad('slow',3,'Dm7 Bbmaj7 F/A',3,53,69,42); C.slowdown(7.05,7.62)
C=cue('shut','drawer',20.3,100,fo=.8); X=At(C)
for t,d,n in ((20.4,.62,'D3'),(21.0,.62,'C3'),(21.6,.62,'Bb2'),(22.2,1.6,'A2')): X('cello',t,d,n,66); X('piano',t,d+.3,nn(n)-12,46)
C=cue('hope','drawer',23.9,84,fo=1.2,lv=1); X=At(C); C.seq('violin',0,J(M[4:8]),62,12,1.03); C.seq('flute.h',0,J(M[4:8]),54,12,1.0); C.pad('str.c',0,'Gm7 C7sus4 C7 F',3,53,72,54,4); C.arp('harp',0,'Gm7 C7sus4 C7 F','0 2 3 4 5 4',.5,41,50); C.seq('cello.h',0,'G2:3 C3:3 Bb2:3 A2:1.5 F2:2.4',56,0,1.02); C.n('horn.h',9,3.6,['A3','C4'],52); X('cel',30.4,1.6,['A5','C6'],52)
# ------------------------------------------------------------------ 10 the message
C=cue('desk','message',.9,84,fo=.35,lv=-1); X=At(C); C.pad('slow',0,'Bbmaj7:3 C7sus4:1.7',3,55,72,50); X('cel',2.5,1.2,['F5','C6'],52); C.swell('slow',(0,40),(3.2,110),(3.5,0))
C=cue('mom2','message',6.62,84,fo=1.0,lv=1.5); X=At(C); piano(C,0,(0,1,2,3),62); C.pad('slow',3,'Dm7 Bbmaj7 F/A',3,53,69,44); C.seq('cello.h',6,'Bb2:3 A2:3',44,0,1.02)
C=cue('again','message',15.85,120,fo=.3); X=At(C)
for t in (15.95,17.12,18.25): X('piano',t,.3,'F4',58); X('piano',t+.24,.3,'G4',58); X('piano',t+.48,.5,'A4',62); X('piano.c',t,.8,['F2','C3'],50)
C=cue('scarf','message',19.25,84,fo=1.0,lv=1); C.seq('violin',0,J(M[6:8]),62,12,1.03); C.seq('piano',0,J(M[6:8]),58); C.pad('str.c',0,'C7 F',3,55,72,54,4); C.arp('harp',0,'C7 F','0 2 3 4 5 4',.5,41,48); C.n('horn.h',3,3,['A3','C4'],48)
C=cue('gears','message',22.4,150,fo=1.2); X=At(C); C.seq('mbox.h',0,'D5:.5 A5 F5 A5 '*5,46,0,.6); X('strlo',22.5,3.6,['D3','A3'],46); X('slow',24.2,1.9,['C4','E4'],46)
for t,n in ((25.96,'A5'),(26.36,'C6'),(26.76,'F6')): X('cel',t,1.8,n,84); X('mbox',t,1.6,n,68)
X('slow',25.96,2.6,['F3','C4','F4','A4'],60); X('harp',25.96,1.8,'F2',64); X('horn.h',25.96,2.4,['F3','C4'],50)
# ------------------------------------------------------------------ 11 the snow
C=cue('snow','snow',.15,96,fo=.9); X=At(C); C.seq('cel',0,'A5:.5 F5 D5 A5 G5 E5 C5 G5 F5 D5 Bb4 F5',58,0,1.4); C.pad('slow',0,'Dm C Bb',2,62,79,46); C.swell('slow',(0,60),(2.5,100),(4.2,20))
C=cue('track','snow',4.24,60/.435,fo=.25); X=At(C); C.seq('bass',0,'D2:1. - A1. - D2. - A1. -',72); C.seq('pizz.c',0,'- D3+F3+A3:1. - D3+F3+A3:1. - D3+F3+A3:1. - C#3+G3+A3:1.',60); dot(C,8,(0,1),1,v=80,snare=0)
for k in range(8): C.n('drum',8+k,.1,69,44 if k%2 else 34)
for t,n in ((12.36,'D2'),(12.78,'A1')): X('tuba',t,.32,n,100); X('timp',t,.5,nn(n)+(0 if n=='D2' else 12),90); X('contra',t,.35,nn(n) if n=='D2' else 'A1',90)
for i,n in enumerate('D5 E5 F5 E5 D5 E5 F5 A5'.split()): X('xyl',13.1+.2*i,.08,n,70); X('pizz',13.1+.2*i,.08,n,68)
X('glock',14.86,.5,'D7',66); X('pizz',14.86,.12,['D5','A5'],76)
C=cue('creep','shop',.1,60/.39,fo=.3); X=At(C); C.seq('bass',0,'D2:1. - F2. - G#2. - A2. - G#2. -',78); C.seq('pizz.h',1,'A3:1. - A3. - B3. - C4. - B3. -',62); X('trem',2.4,5.3,['D3','A3'],44); X('trem',5.4,2.3,['F4'],44); X('trem',6.6,1.1,['G#4'],48); C.swell('trem',(2.2,15),(7.3,115),(7.52,0)); roll(C,'timp',6.7,7.55,'D2',24,76)
for i,(t,c) in enumerate(((7.68,'Ddim'),(9.32,'Dm'),(10.04,'Ebm'),(10.44,'Em'))):
    r,pc,bs=ch(c); lo=36+bs+(0 if bs>1 else 12); X('timp',t,.5,lo,84+4*i); X('contra',t,.45,lo,92); X('trem.h',t,.5,voice(pc[:3],57,72,None,3),92+4*i); X('brass',t,.3,[lo+12]+voice(pc[:3],50,64,None,3),84+6*i)
C=cue('turn','shop',13.2,100,fo=.4); X=At(C); X('trem',13.3,2.0,['D4','G#4','D5'],60); C.swell('trem',(0,12),(1.95,122),(2.1,0)); C.add(13.4-13.2,theremin([(0,'D4',.3),(1.0,'A4',.7),(1.75,'D5',1)],.1),.8); roll(C,'timp',.6,2.05,'D2',20,88)
for i in range(8): X('clar',15.42+.2*i,.12,74-i,84-4*i); X('pizz',15.42+.2*i,.12,74-i,84-4*i); X('bsn',15.42+.2*i,.1,50-i,72-4*i)
X('glock',17.08,.5,'D7',70); X('pizz',17.08,.12,['D5','F5'],78); X('pizz',17.86,.1,'A5',56); X('pizz',18.06,.1,'A5',52)
# ------------------------------------------------------------------ 12 Wren and Otto
C=cue('aside','wren',.05,112,swing=.6,fo=.3); X=At(C); C.seq('pizz',0,'D4:1. F4. A4. F4. G4. E4. -',74); C.seq('bass',0,'D2:1. - A1. - A1. - -',74); hats(C,0,6,38); X('bsn',3.98,.12,'A2',84); X('bsn',4.18,.22,'D2',88); X('pizz',4.18,.2,['D3','F3'],70)
WR=['C5:.5. F5. A5. F5. G5 E5 C5:1.','D5:.5. F5. Bb5. F5. A5:1 F5:1.','G5:.5. E5. C5. E5. F5:.5 G5 A5:1','Bb5:.5. G5. E5. G5. F5:1. C5:.5. F5:.5.']; WC=['F C7','Bb F','C7 F','C7 F']
def wren(C,b,bars,v=80,p='clar'):
    for i in bars: C.seq(p,b,WR[i],v); C.seq('mar.h',b,WR[i],v-6,-12); C.oom(b,WC[i],2,'bass','pizz.c',55,69,70); [C.n('drum',b+k+.5,.1,70,38) for k in range(4)]; b+=4
C=cue('wren','wren',7.15,118,fo=.25); X=At(C); wren(C,0,(0,1)); C.seq('pizz',8,'G4:.5. E4. F4:1.',76); C.seq('bass',8,'C2:1. F2.',76)
C=cue('lock','wren',16.08,120,fo=.3); X=At(C); X('pizz',16.12,.12,'C4',74); X('pizz',16.34,.16,['F3','A3'],78); X('bsn',16.34,.16,'F2',76)
C=cue('otto1','wren',19.6,60/.438,fo=.8,lv=-.5); X=At(C); b=0
for i in range(7): C.seq('accord',b,A[i],76,0,.96); C.waltz(b,ACH[i],'bass','gtr.c',55,69,64); C.seq('mbox.x',b,A[i],50,12); b+=3
C=cue('bird','wren',31.96,60/.52,fo=1.4); X=At(C); C.seq('piano',0,'A4:2 C5 F5:2.5 -:1.5 E5:2 C5:2',58,0,1.05); C.arp('piano.c',0,'Bbmaj7 F/A','0 2 3 4 3 2 3 2',.5,34,42,2.4); C.pad('slow',0,'Bbmaj7:4 F/A:4.4',4,55,70,44); C.seq('cello.h',0,'Bb2:4 A2:4.4',50,0,1.02)
# ------------------------------------------------------------------ 13 forty years
C=cue('shop40','otto',.28,60/.438,fo=.9,lv=.5); X=At(C); b=0; C.rit(18.5,21,.72)
for i in range(7):
    C.seq('accord',b,A[i],86,0,.93); C.seq('clar.h',b,A[i],72,-3 if 0 else 0); C.seq('violin.h',b,A[i],70,12); C.seq('glock.x',b,A[i],54,12,.5); C.waltz(b,ACH[i],'bass','gtr.c',55,69,74); C.arp('pizz.c',b,ACH[i],'2 3 4 5 4 3',.5,53,50,.6)
    C.n('drum',b,.2,36,54) if i<6 else 0; C.n('drum',b+1,.1,42,40) if i<6 else 0; C.n('drum',b+2,.1,42,36) if i<6 else 0; b+=3
C=cue('losing','otto',10.75,110,fo=1.5,lv=-1); X=At(C)
C.seq('mbox',0,'A5:2 C6:1 | F6:2 -:1 | D6:2 Bb5:1 | -:1 -:2 | G5:1 -:1 Bb5:1 | -:3',66); C.seq('accord.h',0,'A4:2 C5:1 | -:2 C5:1 | D5:2 -:1',54); C.waltz(0,'F F',cp='gtr.c',lo=55,hi=69,v=56); C.waltz(6,'Bb F',None,'gtr.c',55,69,44); C.pad('slow',0,'F Dm Bb F Gm',3,55,70,38)
C=cue('drawers','otto',18.7,100,fo=1.2); X=At(C)
for t,d,c in ((18.75,1.05,'Dm'),(19.8,1.05,'Bb'),(20.85,1.05,'Gm'),(21.9,1.9,'A7sus4')): r,pc,bs=ch(c); vo=voice(pc,53,69,C.prev.get('slow'),3); C.prev['slow']=vo; X('slow',t,d+.05,vo,52); X('cello',t,d+.03,36+bs+(12 if bs<2 else 0),56)
for i,n in enumerate(('A3','G3','F3','E3','D3','C#3')): X('pizz',21.45+.3*i,.15,[nn(n),nn(n)-12],62+3*i)
# ------------------------------------------------------------------ 14 why
C=cue('doors','why',2.86,100,fo=.2); X=At(C)
for k in range(4): t=2.98+.885*k; n=[('F3','C4'),('G3','C4'),('A3','C4'),('Bb3','D4')][k]; X('pizz',t,.12,list(n),74); X('bass',t,.15,'F2' if k%2==0 else 'C2',74); X('bsn',t+.5,.1,'Ab2',74); X('bsn',t+.64,.18,'G2',78)
C=cue('kind','why',9.9,100,fo=.3); X=At(C); X('pizz',10.3,.12,'C4',70); X('pizz',10.5,.16,['F3','A3'],74); X('clar',10.3,.1,'G4',60); X('clar',10.5,.16,'F4',62)
C=cue('count','why',11.2,120,fo=.25); X=At(C); C.oom(0,'F F F F Bb Bb Bb C7 C7 Dm Dm',1.6 if 0 else 1.5,'bass','pizz.c',55,69,68,off=.75)
def run(t,n,span,lo,hi,sc,v=64,p='mar'):
    k=[q for q in range(nn(lo),nn(hi)+1) if q%12 in sc]; r=np.random.default_rng(n); j=len(k)//3
    for i in range(n): j=int(np.clip(j+r.choice([-1,1,1,2,-2]),0,len(k)-1)) if n>9 else int(i*(len(k)-1)/(n-1)); X(p,t+span*i/n,.1,k[j],v+r.integers(-6,8))
run(12.83,9,.95,'F4','A5',(5,9,0)); run(14.62,60,1.35,'F4','F6',(10,2,5,7)); run(16.16,212,1.9,'C4','C7',(0,4,7,10),56); run(16.16,106,1.9,'C5','C7',(0,4,7,10),50,'xyl.h')
for i,n in enumerate(('C4','D4','E4','F4','G4','A4','Bb4','B4')): X('pizz',18.6+.24*i,.12,n,66+3*i); X('bsn',18.6+.24*i,.1,nn(n)-24,60+3*i)
C=cue('how','why',26.0,72,fo=1.6,lv=-1); X=At(C); X('cello',26.1,1.0,'A2',60); X('cello',27.1,.55,'C3',60); X('cello',27.6,2.4,'F3',64); X('slow',26.1,1.5,['D3','F3'],44); X('slow',27.6,2.6,['D3','A3','C4'],46)
# ------------------------------------------------------------------ 15 the tune
C=cue('known','hum',23.3,60/.438,fo=1.2); X=At(C); C.seq('cel',0,J(A[:3])+' A4:4',66,12,1.3); C.pad('slow',0,'F F Bb',3,57,72,48); C.pad('str.c',9,'F:4.2',3,53,72,66,4); C.n('horn.h',9,4,['A3','C4'],58); C.n('harp',9,2,'F2',66); C.n('contra',9,4,'F2',60); C.swell('str.c',(3.6,70),(4.6,118),(5.6,60))
C=cue('sheet','hill',.1,92,fo=.25); X=At(C); C.pad('strlo',0,'Dm:3 Bb:1.4 C:1.3',3,48,64,50,3); C.arp('harp',0,'Dm Bb','0 2 3 4 5 4',.5,38,48); C.seq('eh',0,'A4:1.5 C5:.5 D5:1 -:.2',56); C.swell('strlo',(0,50),(3.3,120),(3.75,20))
C=cue('summer','hill',3.87,60/.438,fo=.2,lv=2.5); X=At(C); organ(C,0,range(5)); C.slowdown(5.55,6.95)
C=cue('shame','hill',10.95,100,fo=1.2); X=At(C)
for t,d,c,m in ((11.0,1.2,'Dm','A4'),(12.2,1.2,'Bb','G4'),(13.4,1.2,'Gm','F4'),(14.6,1.4,'A7sus4','E4')): r,pc,bs=ch(c); vo=voice(pc,50,65,C.prev.get('slow'),3); C.prev['slow']=vo; X('slow',t,d+.05,vo,50); X('violin',t,d+.03,m,52); X('cello',t,d+.03,36+bs+(12 if bs<2 else 0),52)
# ------------------------------------------------------------------ 16 two thousand and six parts
C=cue('horse','parts',2.36,100,fo=1.0,lv=-1); X=At(C)
for t,n in ((2.4,'A5'),(2.78,'C6'),(3.16,'F6')): X('cel',t,1.8,n,78); X('mbox.h',t,1.6,n,60)
X('slow',2.4,5.2,['D3','A3','D4','F4'],44); X('slow',5.3,2.5,['C4'],40)
C=cue('whole','parts',7.95,60/.547,fo=1.0,lv=1.5); X=At(C)
for i in range(3): b=3*i; C.seq('str',b,A[i],78,0,1.03); C.seq('horn.h',b,A[i],70,-12,1.03); C.pad('strlo.c',b,[ACH[i]],3,50,65,58,3); C.arp('harp',b,ACH[i],'0 2 4 6 5 3',.5,41,54); C.n('contra',b,2.9,{'F':'F2','Bb':'Bb1'}[ACH[i]],62)
C.seq('str',9,'A4:2',72); C.pad('strlo.c',9,'F:2',3,50,65,56,3); C.n('contra',9,2,'F2',60)
C=cue('blue','parts',13.2,116,fo=.2); X=At(C)
for k,c in enumerate(('Bb','Bb','C','C','Dm','Dm','C/E','C/E','F','Gm','C')):
    r,pc,bs=ch(c); vo=voice(pc,55,70,C.prev.get('pizz.c'),3); C.prev['pizz.c']=vo; C.n('pizz.c',k,.2,vo,56+3*k); C.n('pizz.c',k+.5,.2,vo,46+3*k); C.n('bass',k,.4,36+bs-(12 if bs>9 else 0)+(12 if bs<2 and 0 else 0),64+2*k)
C.pad('str.x',0,'Bb C Dm C/E',2,58,72,50); C.swell('str.x',(0,40),(5.4,120),(5.9,0)); roll(C,'timp',5.0,5.88,'C2',20,74)
C=cue('list!','parts',19.16,131,fo=.5,lv=1.5); X=At(C); b=dot(C,0,(0,1),0,'horn',12); C.seq('tpt.h',0,'F4:1. C4. F4:.5 G4 A4:1. Bb4:1 A4:.5 G4 F4:.8.',80); C.seq('bsn.h',0,'F3:1. C3. F3:.5 G3 A3:1. Bb3:1 A3:.5 G3 F3:.8.',80); C.pad('str.c',0,'F Bb:2 F:1',4,57,74,70)
C.n('str',7,1.4,['A4','C5','F5'],96); C.n('brass',7,1.2,['F3','A3','C4','F4'],92); C.n('contra',7,1.3,'F2',94); C.n('timp',7,.8,'F2',94); C.n('orch',7,2,59,82); roll(C,'timp',2.75,3.18,'C2',30,86)
# ------------------------------------------------------------------ 17 the square
C=cue('siren','siren',2.2,100,fo=.3); X=At(C); roll(C,'timp',.0,.5,'C2',24,70)
for t,n in zip((2.97,3.37,3.72,4.07),('F4','A4','C5','F5')): X('xyl',t,.1,n,80); X('pizz',t,.12,[nn(n),nn(n)-12],80); X('glock.x',t,.3,nn(n)+12,60)
X('tuba',4.5,.25,'F2',86); X('pizz',4.5,.2,['F3','C4'],86)
C=cue('nine','square',4.3,100,fo=.3); X=At(C); X('pizz',4.4,.1,'C4',72); X('pizz',4.6,.16,['F3','A3'],76); X('bsn',4.6,.16,'F2',76)
C=cue('need','square',5.55,104,fo=.4); X=At(C)
for k,c in enumerate('F F F F Bb Bb Bb Bb C C'.split()):
    r,pc,bs=ch(c); vo=voice(pc,55,70,C.prev.get('str.c'),3); C.prev['str.c']=vo; C.n('str.c',k,.32,vo,72); C.n('str.c',k+.5,.28,vo,58); C.n('bass',k,.35,{'F':'F2','Bb':'Bb1','C':'C2'}[c],70)
C.seq('horn.h',0,'C4:2 F4:2 F4:1.5 E4:.5 D4:2 E4:1.6',62); X('clar',11.4,.55,'A4',60); X('clar',12.0,.55,'G4',58); X('clar',12.6,1.0,'E4',58); X('slow',11.4,2.3,['A3','C4','E4'],44)
C=cue('speech','square',17.05,96,fo=1.2,lv=1.5); X=At(C); sp=['F4:2 A4:1','D5:2 A4:1','Bb4:2 G4:1','F4:2 E4:1']; hc='Dm Dm/F Gm A7sus4'.split()
for i in range(4): b=3*i; C.seq('cello',b,sp[i],66,-12,1.03); C.seq('violin.h',b,sp[i],54,0,1.03) if i else 0; C.pad('slow',b,[hc[i]],3,53,69,46+3*i,3); C.n('contra',b,2.9,{'Dm':'D2','Dm/F':'F2','Gm':'G1','A7sus4':'A1'}[hc[i]],50+3*i)
C=cue('didnt1','square',25.2,72,fo=1.2); X=At(C); X('piano',25.32,1.2,'D4',56); X('piano',26.62,.5,'C4',54); X('piano',26.95,1.8,'A3',58); X('piano',26.95,1.8,'F2',48)
C=cue('driver','square',28.4,60/.56,fo=.9,lv=1); X=At(C)
for i in range(4): b=3*i; C.seq('clar',b,B[i],66,-12,1.0) if i<2 else C.seq('str',b,B[i],70,0,1.03); C.pad('slow',b,[BCH[i]],3,55,71,46+4*i,3); C.arp('harp',b,BCH[i],'0 2 4 5 4 2',.5,41,48); C.n('cello.h',b,2.9,{'Dm':'D3','Am':'C3','Bb':'Bb2','F':'A2'}[BCH[i]],56)
up(C,'cel',35.1-28.4,.12,'A5 C6 F6',60)
# ------------------------------------------------------------------ 18 everything stops working
C=cue('undo','undo',.2,60/.49,fo=1.2); X=At(C)
C.seq('mbox',0,J(A[:4]),72,12); C.seq('clar.h',0,J(A[:2])[:-5],64); C.seq('violin.h',0,A[0]+' F5:2',58,0); C.waltz(0,'F F Bb',None,'pizz.c',55,69,60); C.waltz(0,'F F','bass',None,v=62); C.n('cel.h',9,3,'F5',40)
C=cue('lanterns','march',.0,60/.565,fo=.7,lv=2.5); X=At(C)
for i in range(4): b=3*i; C.seq('horn',b,A[i],84+3*i,-12,1.03); C.seq('choir',b,A[i],82+3*i,0,1.03); C.seq('str.h',b,A[i],70+6*i,0 if i<2 else 12,1.03) if i else 0; C.pad('strlo.c',b,[ACH[i]],3,50,65,60+4*i,3); C.n('contra',b,2.9,{'F':'F2','Bb':'Bb1'}[ACH[i]],70); C.n('timp',b,.6,{'F':'F2','Bb':'Bb2'}[ACH[i]],56+5*i); C.n('tub.h',b,2.5,{'F':'F4','Bb':'Bb4'}[ACH[i]],56); C.arp('harp',b,ACH[i],'0 2 4 6 5 3',.5,41,48)
C.level['choir']=-22
# ------------------------------------------------------------------ 19 all night
C=cue('work','build',.17,60/.42,fo=.08,lv=1); X=At(C); b=0
for sec,bars in (('B',range(8)),('A',range(5))):
    XX,H=(B,BCH) if sec=='B' else (A,ACH)
    for i in bars:
        late=sec=='A'; C.seq('violin',b,XX[i],84,0,.86); C.seq('accord.h',b,XX[i],78,0,.86); C.seq('clar.h',b,XX[i],70,0,.8) if i%4>1 or late else 0; C.waltz(b,H[i],'bass','gtr.c',55,69,76); C.arp('pizz.c',b,H[i],'2 3 4 5 4 3',.5,53,52,.6)
        C.n('drum',b,.1,36,62); C.n('drum',b+1,.1,76,50); C.n('drum',b+2,.1,77,46); C.n('drum',b+2.5,.1,77,36)
        if late: C.seq('str.h',b,XX[i],72+4*i,12,1.0); C.pad('horn.h',b,[H[i]],3,50,65,60+4*i,3); C.n('orch',b,.4,36,60)
        b+=3
C.n('brass.h',b,1.0,['C3','G3','Bb3','E4'],86); C.n('trem',b-1,2.2,['G3','Bb3','E4','C5'],80); C.n('contra',b,1.0,'C2',84); C.swell('trem',(0,40),(15.9,40),(16.8,124),(16.95,0)); roll(C,'timp',15.6,16.86,'C2',24,92); C.add(15.1,rcym(1.7,.10),.4)
C=cue('splutter','build',17.42,118,fo=.1,lv=2); X=At(C); organ(C,0,range(1),perc=0); C.slowdown(.42,1.25)
C=cue('list2','build',25.1,104,fo=.4,lv=-1); X=At(C); C.seq('clar',0,'D4:1. A3. D4:.5 E4 F4:1. G4:1 F4:.5 E4:.6',62); C.oom(0,'Dm Dm Gm',2,'bass','pizz.c',54,67,60)
C=cue('mom0','build',29.35,72,fo=1.6); X=At(C); C.seq('piano',0,'F3:2 G3:1 A3:2.6',56,0,1.1); C.pad('slow',0,'Dm7:3 Bbmaj7:2.6',3,50,65,44); C.n('piano.c',0,2.5,'D2',44); C.n('piano.c',3,2.5,'Bb1',44)
# ------------------------------------------------------------------ 20 the last spring
C=cue('mom3','last',2.3,80,fo=.06); X=At(C); piano(C,0,(0,1,2),54); C.pad('slow',0,'F Dm7 Bbmaj7',3,57,72,40); C.slowdown(5.3,5.75)
C=cue('could','last',8.9,76,fo=.1,lv=1); X=At(C); C.seq('cello',0,J(M[4:6])[:-1]+'2',66,-12,1.05); C.pad('slow',0,'Gm7:3 C7sus4:1.9',3,53,69,46,3); C.seq('contra',0,'G1:3 C2:1.9',44); C.slowdown(3.45,4.05)
C=cue('mymom','spring',3.5,76,fo=1.0,lv=.5); X=At(C); piano(C,0,(0,1),54); C.pad('slow',0,'F Dm7',3,57,72,42)
C=cue('anyway','spring',10.0,84,fo=.05,lv=2); X=At(C); C.pad('str',0,'Bb:1.35 C7sus4:1.35',3,60,79,72,4); C.pad('strlo',0,'Bb:1.35 C7sus4:1.35',3,46,60,66,3); C.seq('violin',0,'D5:.7~ F5:.65~ G5:1.35',72,0,1.05); C.n('horn.h',0,1.35,['F3','Bb3'],64); C.n('horn.h',1.35,1.3,['G3','C4'],70); C.swell('str',(0,40),(1.8,124),(1.95,0)); C.swell('strlo',(0,40),(1.8,120),(1.95,0)); roll(C,'timp',1.0,1.9,'C2',16,60)
# ------------------------------------------------------------------ 21 the note
C=cue('dawn','lights',.05,60,fo=.3,lv=-1); X=At(C); C.pad('slow',0,'Dm:1.6 Bb:1.5 C7sus4:1.3',2,57,72,46,3); C.seq('cello',0,'D3:1.6 Bb2:1.5 C3:1.3',50,0,1.02); X('cel',.7,1,'A5',44); X('cel',1.9,1,'F5',42); X('cel',3.2,1,'G5',44); C.swell('slow',(0,40),(4.2,110),(4.42,0))
C=cue('bulbs','lights',4.72,60/.438,fo=.5,lv=1.5); X=At(C); C.gliss('harp',.05,1.5,'C3','C6',(0,4,7,10,2),52,76); C.gliss('harp',1.5,3.0,'E3','E7',(0,4,7,10,2),56,92); C.gliss('cel.h',.9,3.0,'C5','C7',(0,4,7,10),50,84); C.gliss('glock.h',1.4,3.02,'G5','C8',(0,4,7),44,80); X('trem',5.0,2.78,['E4','G4','Bb4','C5'],64); X('strlo',5.6,2.18,['C3','G3'],62); C.swell('trem',(.2,10),(2.9,120),(3.08,0)); C.swell('strlo',(.8,20),(2.9,115),(3.08,0)); roll(C,'timp',1.8,3.05,'C2',14,78); C.add(1.1,rcym(1.95,.09),.4)
C=cue('fin1','lights',7.8,60/.438,fo=.6,lv=1); X=At(C); organ(C,0,range(7),v=84); C.pad('slow',9,'F Gm C7:4.4',3,57,72,44,3); C.n('trem',17.6,3.35,['E4','G4','Bb4','C5'],70); C.swell('trem',(7.6,8),(9.1,118),(9.2,0)); roll(C,'timp',18*.438,21*.438-.03,'C2',14,88); C.add(21*.438-2.1,rcym(2.1,.13),.4); C.gliss('harp',19.4*.438,21*.438-.02,'C4','E7',(0,4,7,10,2),50,92)
C=cue('fin2','lights',7.8+21*.438,60/.438,fo=1.0,lv=4.5); X=At(C)
b=tutti(C,0,(7,),'A',104,big=(7,)); b=tutti(C,b,(0,1,2),'B',98,big=(0,)); C.level['choir']=-23
for i in (3,4,5): C.seq('mbox',b,B[i],64,12); C.seq('accord.h',b,B[i],56,0,.9); C.seq('violin.h',b,B[i],48,0,1.02); C.waltz(b,BCH[i],'bass','gtr.c',55,69,52); C.pad('slow',b,[BCH[i]],3,55,70,44,3); b+=3
C.seq('mbox',b,'E5:1 G5',58,12); C.pad('slow',b,'C7sus4:3 F:3.5',3,55,70,44,3); C.n('horn.h',3*8,3.4,['A3','C4'],44); C.n('cel',b+4,2,'A5',44)
C=cue('fin3','lights',7.8+48*.438,60/.438,fo=2.2,lv=5); X=At(C); tutti(C,0,range(8),'A',104,big=(0,2,4,7)); C.n('str',24,3.4,['A4','C5','F5'],96); C.n('choir',24,3.4,['F4','A4','C5'],86); C.n('contra',24,3.4,'F2',88); C.n('horn',24,3.4,['F3','C4'],86); C.gliss('harp',24*.438-1.3,24*.438-.05,'C4','E7',(0,4,7,10,2),60,90); roll(C,'timp',21*.438,24*.438-.02,'F2',30,92); C.n('timp',24,1.5,'F2',98); C.n('orch',24,3,59,92); C.add(24*.438-1.9,rcym(1.9,.11),.4); C.level['choir']=-22; up(C,'glock',24*.438,.09,'F6 A6 C7 F7',64)
C.gliss('harp',.0,.5,'C4','F6',(0,2,5,7,9),60)
# ------------------------------------------------------------------ 22 it didn't
C=cue('didnt','after',.45,84,fo=.25); X=At(C); piano(C,0,(7,),52); C.pad('slow',0,'F:3.1',3,57,72,42)
C=cue('days','after',4.05,108,fo=.2,lv=-.5); X=At(C); wren(C,0,(0,),72); C.seq('clar',4,'D5:.5. F5. Bb5. F5.',72); C.oom(4,'Bb F',2,'bass','pizz.c',55,69,68); C.seq('clar',6,'A5:.5. F5.',70); X('pizz',9.0,.12,'C4',72); X('pizz',9.22,.16,['F3','A3'],76); X('bsn',9.22,.16,'F2',74)
C=cue('six','after',11.25,60/.438,fo=.2,lv=2); X=At(C); organ(C,0,range(6),v=82); C.pad('slow',0,'F F Bb F Gm C7',3,57,72,46,3); C.slowdown(6.75,7.75)
C=cue('again2','after',21.62,60/.438,fo=.9,lv=2.5); X=At(C); organ(C,0,range(3),v=86); C.seq('str.h',0,J(A[:3]),70,12); C.pad('slow',0,'F F Bb',3,57,72,50,3); C.n('orch',0,2,57,50)
# ------------------------------------------------------------------ 23 working on it
C=cue('open','open',.0,132,fo=.2,lv=1); X=At(C); C.rit(15,17,.9)
C.seq('flute',0,'C5:1.5 D5:.5 C5:1 A4 | Bb4:1.5 C5:.5 A4:2 | G4:1 A4 Bb4 D5 | C5:1.5 E5:.5 F5:1. -:1',88); C.seq('violin.h',0,'C5:1.5 D5:.5 C5:1 A4 | Bb4:1.5 C5:.5 A4:2 | G4:1 A4 Bb4 D5 | C5:1.5 E5:.5 F5:1. -:1',80); C.seq('clar.h',0,'A4:1.5 Bb4:.5 A4:1 F4 | G4:1.5 A4:.5 F4:2 | E4:1 F4 G4 Bb4 | A4:1.5 C5:.5 A4:1. -:1',74); C.oom(0,'F F Bb F C7 Gm C7 F',2,'bass','pizz.c',54,69,76); C.arp('harp',0,'F F Bb F C7 Gm C7 F','0 2 4 5',.5,53,46)
for k in range(15): C.n('drum',k,.1,36 if k%2==0 else 38,52 if k%2==0 else 38); C.n('drum',k+.5,.1,42,32)
up(C,'glock.x',.1,.11,'F6 A6 C7 F7',54)
C=cue('wonderful','open',10.1,132,fo=.6,lv=1.5); X=At(C); C.seq('accord',0,'F4:.5. A4. C5. F5. A5:1. -:1',84); C.seq('str',0,'F4:.5. A4. C5. F5. A5:1. -:1 | G5:1 A5:.5 Bb5 A5:1 F5 | E5:.5 F5 G5 E5 F5:1.6',84); C.seq('flute.h',4,'G5:1 A5:.5 Bb5 A5:1 F5 | E5:.5 F5 G5 E5 F5:1.6',78); C.oom(0,'F F C7 F C7 F',2,'bass','pizz.c',54,69,76); C.n('brass.h',10,1.2,['F3','A3','C4'],70); C.n('timp',10,.8,'F2',76); C.n('orch',10,2,57,60)
for k in range(10): C.n('drum',k,.1,36 if k%2==0 else 38,52 if k%2==0 else 38); C.n('drum',k+.5,.1,42,32)
C=cue('clip','clip',.2,120,fo=.2); X=At(C); dot(C,0,(0,1),snare=0,v=78); C.seq('clar.x',4,'- - C5:.5. A4. F4:1.',60); X('pizz',6.98,.12,'C4',74); X('pizz',7.2,.16,['F3','A3'],78); X('bsn',7.2,.16,'F2',78)
# ------------------------------------------------------------------ 24 except
C=cue('theend','loop',.08,60/.438,fo=.03,lv=3); X=At(C)
for p,n,v in (('str',['F4','A4','C5','F5'],92),('brass.h',['F3','C4','A4'],88),('choir',['A4','C5','F5'],84),('contra',['F2'],88),('timp',['F2'],92),('horn',['A3','C4'],80)): X(p,.12,2.6,n,v)
C.seq('glock',.2,'F6:.4 A6 C7 F7:2',62); X('orch',.12,2,59,86); C.ns('accord.h',.04,2.4,['F4','A4','C5'],70); C.end=2.33-.08
C=cue('sneak3','loop',2.88,120,swing=.6,fo=.2); X=At(C); sneak(C,0,(0,1,2,3)); X('pizz',11.56,.25,['D3','A3','D4'],106); X('bass',11.56,.3,'D2',106); X('timp',11.56,.5,'D2',90)
for i,n in enumerate((62,65,69,68,65,62,65,69,74,72,69,65,62,58,57,53)): X('xyl',12.8+.075*i,.06,n+12,78); X('pizz',12.8+.075*i,.06,n,74)
X('mute',15.42,.13,'C4',86); X('mute',15.6,.13,'C4',86); X('mute',15.78,.5,'F4',94); X('bsn',15.42,.12,'E3',76); X('bsn',15.6,.12,'E3',76); X('bsn',15.78,.5,'A2',84); X('pizz',15.78,.2,['F3','C4'],80); X('orch',15.78,.4,81,60)
C=cue('credits','credits',.0,60/.438,fo=.9,lv=4); X=At(C); b=organ(C,0,range(2,8),v=90); 
for i in range(2,8): q=3*(i-2); C.seq('str.h',q,A[i],80,12,1.0); C.pad('strlo.c',q,[ACH[i]],3,50,65,62,3); C.n('orch',q,.4,36,62)
C.n('brass.h',15,2.6,['F3','A3','C4'],82); C.n('timp',15,1.4,'F2',90); C.n('orch',15,2.6,59,76); C.n('str',15,2.8,['A4','C5','F5'],84); C.n('contra',15,2.8,'F2',84); up(C,'glock',15*.438,.08,'F6 A6 C7 F7',60)
REF=-20.5
def one(k):
    C=CU[k]; d,w=C.play(None); I=ir(1.9 if C.room=='hall' else .9); y=d.copy()
    for c in range(2): y[:,c]+=fftconvolve(w[:,c],I[:,c])[:len(y)]*.9
    n=int(.5*SR); g=np.ones(len(y)); f=max(1,int(C.fi*SR)); ends=[e[0]+e[1] for p in C.ev for e in C.ev[p]]+[t+len(x)/SR for t,x,_ in C.extra]; last=max(ends)
    e=int(((C.end if C.end else last+C.fo+.9)+.5)*SR); L=lufs(y[:e]); y*=10**((REF+C.lv-L)/20)
    if C.end: y=y[:e+int(.02*SR)]; y[e:]*=np.linspace(1,0,len(y)-e)[:,None]
    else: y=y[:min(len(y),e+int(1.6*SR))]; a=int((last+.5+min(.25,C.fo*.4))*SR); m=len(y)-a; y[a:]*=np.exp(-np.arange(m)/SR*(2.2/(C.fo+.35)))[:,None]*np.linspace(1,0,m)[:,None]**.5
    return k,y.astype(np.float32),L,C.info
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import time; t0=time.time(); only=set(sys.argv[1:]); N=int((DUR+3)*SR); out=np.zeros((N,2),np.float32); st={}
    ks=[k for k,c in enumerate(CU) if not only or c.name in only]
    with ProcessPoolExecutor(3) as ex:
        for k,y,L,inf in ex.map(one,ks):
            C=CU[k]; i=int((C.at-.5)*SR); j=max(0,-i); y=y[j:]; i+=j; m=min(len(y),N-i); out[i:i+m]+=y[:m]; st[C.name]=(round(C.at,2),round(L,1),inf)
    sf.write('audio/music.wav' if not only else 'audio/music_part.wav',out,SR,subtype='FLOAT'); json.dump({k:[v[0],v[1],{a:float(b) for a,b in v[2].items()}] for k,v in st.items()},open('audio/.band/info.json','w')); print(len(ks),'cues',round(time.time()-t0,1),'s, peak',abs(out).max(),'LUFS',round(lufs(out),1))
