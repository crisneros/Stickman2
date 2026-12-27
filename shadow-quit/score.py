"""The score, for a small 1930s dance band. One tune runs through the film and it is built like Norman and his shadow: a phrase, then the same phrase an octave lower.
When the shadow quits, the echo is missing and the tune has holes in it. The rabbit brings it back, on the pier they play it together,
and on the beach the echo comes in just a little bit before the tune does.      python3 score.py [names of cues]  ->  audio/music.wav"""
import sys,os,json,re
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','broken-things')); os.chdir(HERE)
import numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
import band; from band import *
INS.update(uke=(24,.24,-25,.24,.003),banjo=(105,.28,-26,.2,.003),honky=(3,-.12,-22,.2,.004),sax=(65,.16,-23,.24,.008),tsax=(66,-.2,-24,.24,.008),ub=(32,.05,-22,.2,.004),jg=(26,.26,-27,.2,.004),asax=(65,.26,-24,.26,.008),pno=(0,-.05,-22,.36,.005))
band.LEAD.update(flute=.055,clar=.05,slow=.18,horn=.085)
T=json.load(open('src/timeline.json')); SC={s['name']:s for s in T['scenes']}; DUR=T['dur']; LN=T['lines']; CU=[]
class Tune(Cue):
    def ns(s,p,t,d,n,v=80):   # no kettledrum goes below C
        if p=='timp': n=[nn(q)+(12 if nn(q)<36 else 0) for q in (n if isinstance(n,(list,tuple)) else [n])]
        return super().ns(p,t,d,n,v)
    def gliss(s,p,t0,t1,a,b,scale=(0,2,4,5,7,9,10),v=60,v1=None): return super().gliss(p,t0,t1,a,b,scale,v,v1)
    def arp(s,p,b,chords,pat='0 2 3 4 5 4 3 2',step=.5,base=41,v=60,leg=1.6,beats=None):   # chords may carry their own length: 'Gm7:2'
        P=pat.split()
        for c in chords.split():
            c,_,d=c.partition(':'); d=float(d) if d else beats or len(P)*step; k=max(1,int(round(d/step))); super().arp(p,b,c,' '.join((P*4)[:k]),step,base,v,leg,d); b+=d
        return b
def cue(name,sc,off=0,bpm=None,swing=.64,**k):
    fx=k.pop('fx',None); s=SC[sc]; C=Tune(name,s['t0']+off*60/s['bpm'],bpm or s['bpm'],swing=swing,**k); C.fx=fx; CU.append(C); return C
# ------------------------------------------------------------------ the tune
MB=['C5:1.5 A4:.5 D5:1 C5:1','C5:1.5 A4:.5 D5:1 C5:1','F5:1.5 D5:.5 C5:1 A4:1','F5:1.5 D5:.5 C5:1 A4:1','Bb4:1.5 G4:.5 D5:1 Bb4:1','Bb4:1.5 G4:.5 D5:1 Bb4:1','G4:.5 A4 Bb4 C5 E5:1 D5:1','C5:3 -:1',
    'C5:1.5 A4:.5 D5:1 C5:1','C5:1.5 A4:.5 D5:1 C5:1','Eb5:1.5 C5:.5 F5:1 Eb5:1','Eb5:1.5 C5:.5 F5:1 Eb5:1','D5:1.5 Bb4:.5 F5:1 D5:1','Db5:1.5 Bb4:.5 F5:1 Db5:1','C5:1.5 A4:.5 G5:1 E5:1','F5:3 -:1']
CB=['F6','F6','Dm7','Dm7','Gm7','Gm7:2 C7:2','C7','C7','F6','F6','F7','F7','Bb6','Bbm6','F6/C:2 C7:2','F6']
MM=['A4:1.5 F4:.5 Bb4:1 A4:1',0,'D5:1.5 Bb4:.5 A4:1 G4:1',0,'G4:1.5 E4:.5 Bb4:1 G4:1',0,'E4:.5 F4 G4 A4 C#5:1 Bb4:1','A4:3 -:1']; J=' '.join
FILL='G3:.5 A3 Bb3 C4 E4:1 D4:1'   # what the shadow answers in the eighth bar
def call(C,b,i,p='mute',v=84,tr=0,m=MB): return C.seq(p,b,m[i],v,tr)
def echo(C,b,i,p='clar',v=74,tr=-12,m=MB): return C.seq(p,b,m[i],v,tr)
def toks(chs,beats=4):
    o=[]; b=0
    for c in chs.split() if isinstance(chs,str) else chs:
        for k in c.split():
            n,_,d=k.partition(':'); d=float(d) if d else beats; o.append((b,d,n)); b+=d
    return o
def two(C,b,chs,bp='tuba',cp='banjo',v=74,lo=53,hi=69,n=3,dr=1,leg=.32):   # bass, chord, bass, chord
    for o,d,c in toks(chs):
        if c!='-':
            r,pc,bs=ch(c); low=36+bs if 36+bs<=43 else 24+bs; f=low+7 if low+7<=45 and '/' not in c else low-5
            for i in range(int(d)):
                if i%2==0 and bp: C.n(bp,b+o+i,.6,(low if i%4==0 else f if d>2 else low),v*(1 if i%4==0 else .92))
                if i%2 and cp:
                    for q in cp.split('+'): C.stab(q,b+o+i,c,leg,lo,hi,v*.78,n)
                if dr: C.n('drum',b+o+i,.1,(36 if i%2==0 else 38),(44 if i%2==0 else 40)*dr); C.n('drum',b+o+i+.5,.08,42,24*dr) if i%2 else 0
def walk(C,b,chs,p='ub',v=82):   # a walking bass
    K=toks(chs); last=36
    for j,(o,d,c) in enumerate(K):
        if c=='-': continue
        r,pc,bs=ch(c); rt=min([bs+12*k for k in (2,3)],key=lambda x:abs(x-last)+(6 if x<28 or x>43 else 0)); nx=next((ch(q[2])[2] for q in K[j+1:] if q[2]!='-'),bs); third=rt+((pc[1]-bs)%12); fifth=rt+((pc[2]-bs)%12); six=rt+((pc[3]-bs)%12 if len(pc)>3 else 9); up=j%2==0
        nxr=min([nx+12*k for k in (2,3)],key=lambda x:abs(x-fifth)); ap=nxr-1 if up else nxr+1
        line=([rt,third,fifth,ap] if up else [rt,fifth-12 if fifth-12>=28 else fifth,six-12 if six-12>=28 else six,ap]) if d>=4 else [rt,ap] if d==2 else [rt]
        for i,q in enumerate(line[:int(d)]): C.n(p,b+o+i,.92,q,v*(1 if i%2==0 else .94))
        last=line[-1]
def chop(C,b,chs,p='jg',v=54,lo=52,hi=67):
    for o,d,c in toks(chs):
        if c!='-':
            for i in range(int(d)): C.stab(p,b+o+i,c,.3,lo,hi,v*(1.12 if i%2 else 1),4)
def ride(C,b,n,v=50,hat=1,kick=1):
    for i in range(int(n)):
        C.n('drum',b+i,.2,51,v*(1.12 if i%2 else 1)); C.n('drum',b+i+.5,.2,51,v*.78) if i%2 else 0
        if hat and i%2: C.n('drum',b+i,.1,44,v*1.05)
        if kick: C.n('drum',b+i,.1,36,v*.62)
def brushes(C,b,n,v=34):
    for i in range(int(n)): C.n('drum',b+i,.1,38 if i%2 else 36,v*(1 if i%2 else .9)); C.n('drum',b+i+.5,.08,42,v*.6)
def notes(text,tr=0):
    d=1; b=0; o=[]
    for k in text.split():
        if k=='|': continue
        m=re.match(r'([^:.>~!]+)(?::([\d.]*\d))?([.>~!]*)$',k); d=float(m[2]) if m[2] else d
        if m[1]!='-': o.append((b,d,nn(m[1])+tr,m[3]))
        b+=d
    return o
def block(C,p,b,text,chs,v=84,tr=0,n=3,leg=.88):   # the tune on top, chord notes packed underneath: a section of horns
    K=toks(chs)
    for o,d,m,f in notes(text,tr):
        c=[k for k in K if k[0]<=o+1e-6]; pc=ch((c[-1] if c else K[0])[2])[1]; L=[m]; q=m-3
        while len(L)<n+1 and q>m-15:
            if q%12 in pc and q%12!=m%12: L.append(q)
            q-=1
        C.n(p,b+o,d*(.42 if '.' in f else leg),L,v*(1.15 if '>' in f else 1))
def hit(C,b,c='F6',v=98,d=.35,cy=55,lo=0):
    r,pc,bs=ch(c); C.stab('brass',b,c,d,58,74,v,4); C.stab('honky',b,c,d,50,74,v,5); C.n('tuba',b,d,24+bs if bs>4 else 36+bs-12,v); C.stab('sax',b,c,d,60,76,v*.9,3)
    if cy: C.n('drum',b,.6,cy,v*.8); C.n('drum',b,.2,36,v*.9); C.n('drum',b,.1,38,v*.7)
def roll(C,b0,b1,v0=30,v1=80,key=38,step=1/6):
    k=int((b1-b0)/step); [C.n('drum',b0+i*step,.05,key,v0+(v1-v0)*i/max(1,k-1)) for i in range(k)]
def chrom(C,p,b,a,z,d,v=84):   # a slide in half steps
    a,z=nn(a),nn(z); k=list(range(a,z+(1 if z>a else -1),1 if z>a else -1)); t0,t1=C.t(b,0),C.t(b+d,0)
    for i,q in enumerate(k): C.ns(p,t0+(t1-t0)*i/len(k),(t1-t0)/len(k)*1.3,q,v)
def wah(C,b,n0='Bb4',v=84,p='mute',s=.5,k=3): # wah, wah, waaah
    for i in range(k): C.n(p,b+i*s,s*.9 if i<k-1 else s*2.6,nn(n0)-i,v-3*i)
def steel(C,b,pts,v=.12,send=.5):   # a Hawaiian guitar: every note slides into the next
    t0=C.t(b,0); P=[(C.t(b+q[0],0)-t0,nn(q[1]),C.t(b+q[0]+q[2],0)-t0) for q in pts]; n=int((P[-1][2]+.8)*SR); t=np.arange(n)/SR; f=np.full(n,P[0][1]-2.,float); g=np.zeros(n)
    for i,(a,m,z) in enumerate(P):
        k=int(a*SR); f0=P[i-1][1] if i else m-2; u=np.clip((t[k:]-a)/.11,0,1); f[k:]=f0+(m-f0)*(u*u*(3-2*u)); e=np.exp(-(t[k:]-a)*1.15)*np.minimum(1,(t[k:]-a)/.012); g[k:]=e*np.where(t[k:]>z,np.exp(-(t[k:]-z)*7),1)
    f=f+.16*np.sin(2*np.pi*5.4*t)*np.minimum(1,t/.5); ph=2*np.pi*np.cumsum(440*2**((f-69)/12))/SR; x=sum(np.sin(h*ph)/h**1.25*(1 if h%2 else .8) for h in range(1,8)); x=sosfilt(butter(2,[180,4200],'band',fs=SR,output='sos'),x)*g; C.add(t0,x/np.abs(x).max()*v,send); return C
def strum(C,b,c,v=70,up=0,d=.5,p='uke',lo=62,hi=76):
    r,pc,bs=ch(c); vo=voice(pc,lo,hi,C.prev.get(p),4); C.prev[p]=vo; t=C.t(b)
    for j,q in enumerate(vo[::-1] if up else vo): C.ns(p,t+.013*j,d,q,v-4*j)
def ukes(C,b,chs,v=66):
    for o,d,c in toks(chs):
        for i in range(int(d)): strum(C,b+o+i,c,v*(.8 if i%2==0 else 1),0,.3 if i%2 else .6); strum(C,b+o+i+.5,c,v*.6,1,.16) if i%2 else 0
CLERK='A5:.25. A5. C6:.5. A5:.25. F5. G5:.5.'   # the lady with the lamp for a head
TRY=['C5:.5. A4. F4. A4. C5:1. D5.','C5:.5. A4. F4. A4. G4:1.5 -:.5','D5:.5. B4. G4. B4. D5:1. E5.','D5:.5. Bb4. G4. E4. C4:1.5 -:.5']; TCH='F6 F6 G7 C7'
MARCH=['F5:.5 E5 F5 D5 Bb4:1. F4.','G4:.5 F#4 G4 Bb4 D5:1. G4.','A4:.5 G#4 A4 C5 Eb5:1. C5.','D5:.5 Eb5 D5 C5 Bb4:1. -','F5:.5 E5 F5 D5 Bb4:1. F4.','G4:.5 F#4 G4 Bb4 Eb5:1. G5.','F5:.5 D5 Eb5 C5 D5 Bb4 C5 A4','Bb4:1. F4. Bb4. -']; MCH='Bb Gm F7 Bb Bb Eb F7 Bb'
def march(C,b,bars,v=86,full=1,tr=0,lead='tpt+picc+clar.h'):
    for k,i in enumerate(bars):
        for p in lead.split('+'): C.seq(p,b+4*k,MARCH[i],v*(1 if p=='tpt' else .84),tr+(12 if p[:4]=='picc' else 0))
        two(C,b+4*k,MCH.split()[i],'tuba','tbn.c' if full else 'accord.c',v*.92,50,65,3,0,.28)
        if full:
            for q in range(4): C.n('drum',b+4*k+q,.1,36,v*.62) if q%2==0 else C.n('drum',b+4*k+q,.4,49 if (k%4==0 and q==1) else 59,v*.36); C.n('drum',b+4*k+q,.08,38,v*.5); C.n('drum',b+4*k+q+.5,.08,38,v*.36); C.n('drum',b+4*k+q+.75,.06,38,v*.28) if q%2 else 0
    return b+4*len(bars)
# =================================================================== 1 the letter
C=cue('open','open',lv=.5,fo=.6)
for i in range(4): C.n('xyl',i,.1,'C6' if i%2==0 else 'G5',60); C.n('pizz',i,.2,'F3' if i%2==0 else 'C3',70); C.n('drum',i,.05,76 if i%2==0 else 77,50); C.n('drum',i+.5,.05,70,26)
C.seq('clar',3,'C5:.25 E5 G5 Bb5',58); C.seq('xyl.h',4,'A5:.125 C6 A5 C6 A5 C6 A5 C6',60); hit(C,4,'F6',78,.3,0)
two(C,5,'F6 F6',v=62,dr=.8); call(C,5,0,'mute',76); echo(C,9,1,'clar',76); C.seq('mute',13,'F5:.2.',60)
C.n('trem',14,3.4,['A2','F3','B3'],44); [ (C.n(p,b,d,n,v)) for b,d,v in ((17.7,.3,86),(18.2,.7,92)) for p,n in (('bsn','D2'),('tbn',['Ab2','F3']),('pizz',['D2','D3','B3']),('timp','D2')) ]
C.pad('reed',18.7,'Dm:3.3 Gm:2.7 A7:2.4',2,50,69,62); C.seq('violin',18.7,'A4:1.6 D5:1.1 F5:.6 D5:1.7 Bb4:1 A4:1.2 C#5:.6 E5:.6',66); C.seq('bass',18.7,'D2:3.3 G2:2.7 A2:1',64)
C.seq('bsn',28.45,'C3:.25 A2 D3 C3:.3',74); C.n('pizz',31.4,.2,'F2',70); C.n('pizz',31.9,.2,'C2',66)
hit(C,33.85,'G7',96,.3); C.n('timp',33.85,.6,'G2',88); C.n('pizz',35,.2,['C4','F4','A4'],92); C.n('xyl',35,.1,'A5',86); C.n('pizz',36,.2,['F4','A4','C5'],96); C.n('xyl',36,.1,'C6',90)
C.gliss('xyl',C.t(38.3,0),C.t(39.0,0),'F4','F6',v=60,v1=84); C.stab('brass',39.05,'F6',.25,60,74,88,3); C.n('drum',39.05,.4,55,66)
C.seq('tuba',40,'F2:1. C2.',74); C.n('banjo',41,.2,['A3','C4','F4'],62)
two(C,42,'F6 F6:3',v=76); C.seq('tsax',42,J([MB[0],'F5:1.5 D5:.5 C5:.9']),84,-12); C.seq('clar.h',42,J([MB[0],'F5:1.5 D5:.5 C5:.9']),70); [C.n('drum',42+i,.06,77 if i%2 else 76,56) for i in range(7)]
C.seq('mute',50.6,'C5:1 A4:.5 D5:.9 C5:1.2',62)
# =================================================================== 2 the title: the echo packs a suitcase
C=cue('title','title',lv=3,fo=.4); hit(C,0,'F6',102,.8,49); roll(C,.6,2,30,74)
for i,(n,c) in enumerate(zip('C5 D5 F5 G5 A5 C6'.split(),('F6','F6','F6','C7','F6','F6'))): block(C,'brass',2+.5*i,n+':.4',c,90+2*i); C.n('xyl',2+.5*i,.1,nn(n)+12,84); C.n('drum',2+.5*i,.08,38,70+3*i); C.stab('honky',2+.5*i,c,.2,48,64,84,4)
C.n('tuba',2,.4,'F2',92); C.n('tuba',3,.4,'C2',88); C.n('tuba',4,.4,'F2',92)
for i,(n,c) in enumerate(zip('Bb5 G5 E5 C5'.split(),('C7','C7','C7','C7'))): block(C,'brass',5.5+.5*i,n+':.45',c,96); C.n('xyl',5.5+.5*i,.1,nn(n),84); C.n('drum',5.5+.5*i,.1,38,82); C.stab('sax',5.5+.5*i,c,.3,58,72,84,3)
C.n('tuba',5.5,.4,'C2',94); C.n('tuba',6.5,.4,'G2',90); hit(C,8,'F6',100,.25)
for i,n in enumerate('C3 A2 D3 C3 F2 C3'.split()):
    for p,q in (('bsn',0),('tuba',-12),('pizz',12)): C.n(p,10+i,.45,nn(n)+q,88-9*i)
    C.n('drum',10+i,.05,76 if i%2 else 77,50-5*i)
C.n('drum',15.7,.5,81,46)
# =================================================================== 3 to be fair
C=cue('fair','fair',lv=0,fo=.4); two(C,0,'F6 C7:3',v=62,dr=.7,cp='pizz.c'); C.seq('bsn',0,'F3:.5. A3. C4. A3. G3:1. E3. | Bb2:.5. D3. E3. G3. C3:1.',76)
U='C5:.25. A4. C5. A4. F4:.5. A4. C5:.25. A4. C5. A4. F4:.5. A4.'; C.seq('xyl',8,U,72); C.seq('pizz',8,U,70); two(C,8,'F6 D7:1',v=70); C.seq('xyl',12,'C5:.25. A4. C5. A4. F#4:.3.',72); hit(C,13.3,'D7',70,.15,0); wah(C,15.05,'Bb4',74,s=.38,k=2)
for i,c in enumerate(('Gm7','G7','Gm7','G7','C7','C7','C7','C7')): C.stab('honky',16+i,c,.25,52+i,72+i,78+2*i,4); C.stab('banjo',16.5+i,c,.15,55,70,56,3); C.n('tuba',16+i,.4,('G2','D2','G2','D2','C2','G2','C2','E2')[i],80); C.n('xyl',16+i,.1,nn('G5')+[0,1,2,3,5,6,7,9][i],72)
hit(C,24.05,'F6',76,.2,0)
for b,c,n in ((24.6,'F6','C6'),(26.5,'Bb6','D6'),(28.9,'C7','E6')): C.stab('honky',b,c,.5,52,69,74,4); C.n('glock',b,.6,n,60); C.n('tuba',b,.5,{'F6':'F2','Bb6':'Bb1','C7':'C2'}[c],78)
C.seq('bsn',31,'C3:.25. C3. F2:.5.',76); two(C,32,'F6 C7 F6:2',v=58,dr=.6,cp='pizz.c'); C.seq('clar',32.5,'A4:1.5 G4:.5 A4:1. G4. | Bb4:1.5 A4:.5 Bb4:1. A4.',60)
for i in range(6): C.stab('pizz.c',38.5+.8*i,'F6',.2,53,66,72,3); C.n('xyl',38.5+.8*i,.1,'C6',64); C.n('tuba',38.5+.8*i,.2,'F2',64)
C.pad('str',43,'Bb6:2 F6/A:2 Gm7:2 C7:1.5',2,57,74,66); C.seq('flute',43,'D5:1.5 F5:.5 C5:1.5 A4:.5 Bb4:1 D5 C5:1.4',66); C.seq('bass',43,'Bb2:2 A2 G2 C2:1.5',66)
def ML(b,p='mute',v=80,o=0): C.seq(p,b,'C5:.55 A4:.3 D5:.5 C5:.45',v,o)   # may-be la-ter
C.gliss('flute',C.t(50.0,0),C.t(50.5,0),'C5','C6',v=60,v1=80); two(C,50.5,'F6:3',v=66,cp='banjo'); C.seq('flute',50.5,'C6:.5. A5. C6. A5. F5:.5.',68); C.seq('glock',50.5,'F6:1 C6 A5:.8',50); ML(54.1)
C.n('timp',56.6,1.2,'Bb1',84); C.n('horn',56.6,2.6,['Bb2','F3','D4'],82); C.n('tuba',56.6,2.6,'Bb1',84); C.seq('horn',57.6,'D3:.5 F3 Bb3:1.4',72); ML(60.1,v=76,o=-2)
C.seq('xyl',63,' '.join(['C5:.25. Db5.']*10),76); C.n('trem',63,5,['E4','G4','Bb4'],62); [C.stab('brass',63+q,'Cdim',.2,58,72,74,3) for q in (0,1.5,3,4)]; roll(C,63,68,26,56)
ML(68.6,v=72,o=0); C.seq('bsn',71,'C4:.75 A3:.25 D4:.5 C4:.8',72); C.n('pizz',73.3,.3,['F2','F3','A3'],70)
# =================================================================== 4 the lady from the soup counter
C=cue('mabel','mabel',lv=0,fo=.5); C.arp('harp',0,'F6 Dm7 Gm7:1','0 2 3 4 5 4 3 2',.5,41,56); C.arp('harp',8,'C7','0 2 3 4',.5,36,56); C.seq('violin',0,'C5:3 A4:1 D5:2 C5:2 | E5:1 G5:1.2',74); C.seq('clar',0,'A4:3 F4:1 A4:2 A4:2 | Bb4:1 C5:1.2',58); C.pad('slow',0,'F6 Dm7 C7:2.4',4,52,68,50)
C.n('drum',10.55,.05,37,40); C.seq('mute',11.1,'C5:.55 A4:.3 D5:.5 C5:.5',78)
C.seq('oboe',14,'A4:1.5 F4:.5 G4:1 E4 | F4:2.5',66); C.pad('slow',14,'Dm7:2 C7:2 F6:2.4',2,52,67,52); C.n('glock',18.6,.5,'C6',48)
for i,n in enumerate('F3 E3 D3 C3 Bb2 A2 G2 C3'.split()): C.n('pizz',21+i,.4,n,66); C.stab('cel',21.5+i,('F6','F6','Dm7','Dm7','Gm7','Gm7','C7','C7')[i],.4,64,79,46,3)
C.n('bass',29,.8,'F2',64); C.n('vib',29,1.4,['A3','C4','D4','F4'],54)
# =================================================================== 5 perfectly fine: the tune with nobody answering
C=cue('fine','fine',lv=0,fo=.4); two(C,0,'F6 F6 Dm7 Dm7 Gm7',v=62,dr=.8); C.seq('whis',0,MB[0],72,12); C.n('drum',6,.05,76,50); C.n('drum',7,.05,77,44); C.seq('whis',8,MB[2],72,12); C.n('drum',14,.05,76,50); C.n('drum',15,.05,77,44); C.seq('whis',16,MB[4],72,12); C.seq('clar.h',16,MB[4],56)
C.stab('brass',21,'Cdim',.2,58,72,74,3); C.n('drum',21,.5,55,60)
for i in range(16): C.n('drum',22.5+.25*i,.05,38 if i%4==0 else 42,34+(8 if i%4==0 else 0)); 
C.seq('honky',22.5,'C5:.25. E5. G5. E5. Bb4. E5. G5. E5. C5. E5. G5. E5.',66); C.seq('tuba',22.5,'C2:1. G2. C2.',70); chrom(C,'clar',25.6,'G5','C4',1.1,66); C.gliss('xyl',C.t(26.3,0),C.t(27.4,0),'C6','C4',(0,2,4,6,8,10),66,40)
two(C,29,'Bb6:3',v=58,cp='pizz.c',dr=.6); [C.n(p,32,.8,n,92) for p,n in (('tuba','E1'),('tbn',['Bb2','E3']),('bsn','C#2'))]; two(C,34,'Bb6 F6:3',v=54,cp='pizz.c',dr=.5); C.seq('clar',34,'- - D5:.5. Bb4. F4:1. | - C5:.5. A4. F4:1.',58)
C.seq('bsn',41.5,'G2:1. D3. G2. D3. | C3. G2. C3:.5. E3. G3:1.',72); C.stab('pizz.c',42.5,'Gm7',.2,53,66,56,3); C.stab('pizz.c',44.5,'Gm7',.2,53,66,56,3); C.stab('pizz.c',46.5,'C7',.2,53,66,56,3); C.n('glock',48,.5,'E6',46)
C.pad('str',50,'F6:2 Dm7:2 Gm7:2 C7:2',2,55,72,62); C.seq('clar',50,'A4:1.5 C5:.5 D5:1 C5 | Bb4:1.5 D5:.5 C5:1 E5',62); C.seq('bass',50,'F2:2 D2 G2 C2',62)
C.n('cel',59,.8,['A4','D5'],44); C.n('pizz',62.8,.2,'A3',60); C.n('pizz',63.1,.2,'D3',62); C.n('pizz',66.1,.2,'C4',56); C.n('pizz',66.4,.2,'F3',58)
for i,n in enumerate('E6 D6 C6 Bb5 Ab5 Gb5 E5 D5'.split()): C.n('cel',71.3+.33*i,.6,n,60-3*i); C.n('glock',71.3+.33*i,.6,n,40-2*i)
C.seq('bsn',74,'D3:.5. C#3. D3. A2:1.',78); C.n('pizz',75.5,.4,['A1','A2'],82); C.n('timp',75.5,.6,'A1',60)
# =================================================================== 6 the doctor can see the wall
C=cue('doctor','doctor',lv=0,swing=.6,fo=.5); C.seq('xyl',.4,'D5:.25. F5. A5. D6. C6. A5. F5. D5.',72); C.n('pizz',.4,.2,['D2','D3'],76); C.n('ooh',4.5,1.2,['D4','F4','A4'],54); C.seq('bsn',6,'D2:.5. A2.',70)
SN=['F4:1. A4. D5. A4.','Bb4:1. G4. F4. -','E4:.5. F4. G4:1. Bb4. A4.','A4:.5. B4. C#5:1. - -']
for i,(b,c) in enumerate(((7,'Dm'),(11,'Gm'),(15,'A7'))): C.seq('pizz',b,SN[i],70); C.seq('clar.h',b,SN[i],56); C.seq('bsn',b,('D2:1. - A2. -','G2:1. - D2. -','A2:1. - E2. -')[i],70); C.stab('pizz.c',b+1,c,.2,52,66,50,3); C.stab('pizz.c',b+3,c,.2,52,66,50,3)
C.seq('xyl',13.7,'A5:.125. F5. D5. A4. F4. D4.',66)
C.pad('trem',19.8,'Dm:4 C:4 Bb6:3.5 A7:2.6',4,53,70,50); C.seq('cello',19.8,'D3:4 C3 Bb2:3.5 A2:2.6',70); C.seq('contra',19.8,'D2:4 C2 Bb1:3.5 A1:2.6',62); C.n('vib',24.8,1.5,['D5','A5'],50); C.n('cel',29.5,1.2,['F5','Bb5','D6'],52)
C.n('glock',39.7,1.4,'D6',56); C.n('cel',39.7,1.4,'A6',40); C.pad('slow',41,'Dm:4 Gm6:3 A7:2.6',4,50,66,52); C.seq('violin',41,'D5:1.5 A4:.5 F4:2 | E4:1 G4 Bb4 | A4:2.4',64)
C.n('trem',51,14,['A3'],46); C.n('contra',51,14,['A1'],46); C.swell('trem',(C.t(51),52),(C.t(65),104))
for i in range(13): C.n('pizz',51+i,.15,'D3' if i%2==0 else 'A2',54+2*i)
C.seq('bsn',66,'A2:1.25 F2:.5 Bb2:.8 A2:1.4',72)
# =================================================================== 7 three easy ways
C=cue('cheat','cheat',lv=0,fo=.4); two(C,0,TCH,v=70,cp='banjo+honky.c'); C.seq('clar',0,J(TRY),80); C.seq('xyl.h',0,J(TRY),58,12); wah(C,17,'C5',80,s=.5); chrom(C,'tbn',18.6,'E3','A2',1.0,76)
two(C,20,'F6 F6:2',v=72,cp='banjo+honky.c'); C.seq('clar',20,TRY[0]+' C5:.5. A4. F4. A4.',80); C.seq('xyl.h',20,TRY[0],58,12); C.gliss('str',C.t(25.6,0),C.t(26.9,0),'C4','C6',(0,2,3,5,7,8,11),50,84); C.n('trem',26,3.6,['F4','Ab4','B4','D5'],66); C.seq('flute',26.9,'F5:.25 Ab5 B5 D6 B5 Ab5 F5 Ab5 B5 D6 B5 Ab5',66)
C.gliss('xyl',C.t(30,0),C.t(31.2,0),'C4','C7',(0,2,4,6,8,10),58,80); C.n('pizz',32,.3,['F2','F3'],70); C.n('drum',32,.1,36,60)
C.seq('tuba',33.5,'F1:2. C2. | F1. C2.',84); C.seq('bsn',33.5,'F2:2. C3. | F2. C3.',74); C.seq('clar',34.5,'A4:.5. C5. A4. - -:2 A4:.5. C5. A4. -',56); C.seq('tbn',39.1,'C3:.7 A2:.4 D3:.55 C3:.6',84); C.n('timp',41.9,.6,'F1',74); C.n('timp',43.9,.6,'C2',70)
C.seq('mute',50,'C5:.75 A4:.4 D5:.6 C5:.75',62); C.n('pizz',52.8,.3,['D2','A2','F3'],62)
# =================================================================== 8 the office at the bottom of Lamp Street
C=cue('office','office',lv=-.5,swing=.56,fo=.5,room='hall')
for i in range(8): C.n('pizz',i,.3,('D2','A2','F2','A2','Bb1','F2','A1','E2')[i],62)
C.pad('vib',0,'Dm7 Bbmaj7 Gm7 C7:4',4,57,74,46); C.seq('clar',2,'A3:1.5 F3:.5 Bb3:1 A3 | F3:2.5 -:1.5 | D4:1.5 Bb3:.5 C4:1 G3 | E3:2',60); C.arp('harp',8,'Gm7 C7','0 2 3 4 5 4 3 2',.5,43,44)
C.gliss('harp',C.t(16.1),C.t(16.5),'F4','F6',v=50,v1=70); C.n('cel',16.4,2,['A5','C6','F6'],58); C.n('str',16.4,1.9,['F3','C4','A4'],54)
C.seq('cel',18.3,CLERK,56); C.n('pizz',20.2,.2,'C3',56); C.seq('xyl.h',22.6,' '.join(['C6:.25. A5.']*6),46); C.seq('pizz',22.6,'F3:.5. C3. F3. C3. F3. C3.',54)
for w in (LN['f5']['words'],LN['f6']['words']):
    for q in w:
        if q[0].lower().startswith('sat'): C.ns('bsn',q[1]-C.at,.3,'F2',84); C.ns('pizz',q[1]-C.at,.2,['F2','C3'],70)
C.seq('mute',35.45,'C5:.17. C5. C5. F5:.6',84); C.n('drum',35.95,.5,55,54); C.seq('bsn',38.4,'C3:.4. F2:.6.',78)
C.pad('slow',40,'Bb6:3 Gm7:3 C7:3 F6:2',3,53,69,52); C.seq('clar',42.4,'D4:.5 F4:.5 -:2.6 E4:.5 G4 Bb4:1.2',58); C.n('vib',50.2,1.6,['F4','A4','C5'],54); C.n('pizz',53.7,.2,'C3',62); C.n('pizz',54.1,.3,'F2',64)
for k,i in enumerate((0,3)): C.seq('calli',57.4+4*k*.5,' '.join(re.sub(r':(\d*\.?\d+)',lambda m:':'+str(float(m[1])/2),q) for q in MARCH[i].split()),54,-5)   # a circus, a long way off
C.seq('tuba.h',57.4,'F2:.5. C2. F2. C2. | C2. G2. F2.',50); C.gliss('cel',C.t(66.8),C.t(67.5),'F6','F4',v=52,v1=30); C.seq('mute',67.4,'C5:.7 A4:.35 D5:.55 C5:.8',56)
# =================================================================== 9 the circus
C=cue('circus','circus',lv=1.5,swing=.5,fo=.35); roll(C,0,0.95,40,84); C.n('drum',0,1.2,49,88); march(C,0,(0,1,2,3,4),88); C.n('tuba',20,.4,'Bb1',86); C.stab('brass',20,'Bb',.25,58,74,92,3); C.stab('brass',21,'F7',.2,58,74,90,3); C.n('drum',21.7,.3,36,92); C.n('timp',21.7,.5,'Bb1',92)
march(C,28,(0,1),60,0,0,'calli+clar.h'); C.stab('brass',36,'Bb',.3,58,74,60,3)
C.n('timp',37.2,5.6,'F2',50); roll(C,37.2,43.6,14,52); C.pad('trem',37.2,'Bb:3 Cdim:3.3',3,58,74,56); C.seq('horn',38,'F3:1 Bb3 D4 Gb4:2.4',62)
for i,n in enumerate('Bb3 C4 D4 Eb4 F4 G4 A4 Bb4'.split()): C.n('pizz',44+i,.3,n,72+2*i); C.n('xyl',44+i,.1,nn(n)+12,64+2*i); C.n('bsn',44+i,.4,nn(n)-12,66); C.n('drum',44+i,.05,76,46)
C.n('trem',52.6,9,['Bb5','F5'],50); C.seq('flute',52.6,'Bb5:.5 B5 Bb5 A5 Bb5 B5 Bb5 A5 Bb5 B5 Bb5 A5 Bb5 B5 Bb5 A5',46); C.n('timp',53,8.4,'Bb1',40); C.seq('xyl.h',58,' '.join(['Bb5:.25. A5.']*6),50)
# =================================================================== 10 sixty feet up
C=cue('top','top',lv=-1,swing=.5,fo=.25); C.n('trem',0,34.4,['F5'],44); C.n('violin',0,12,'Bb5',34); roll(C,0,34,12,26,38,1/4)
for b in range(0,34,4): C.n('timp',b,.5,'F1',56); C.n('timp',b+.5,.4,'F1',44)
C.seq('cello',4.2,'Bb3:1 A3:.6',56); C.seq('clar',15.3,'C4:.5 A3:.3 D4:.5 C4:.6',58); C.n('bsn',19,.4,'C3',62); C.n('bsn',19.6,.8,'F2',62); C.seq('cello',27.6,'F3:.5 A3 C4:.6',58); C.n('trem',21,8,['F4','Ab4'],44)
C.seq('pizz',29,'F3:1. Gb3. G3. Ab3. A3. Bb3:.4.',58); C.n('pizz',40.5,.3,'Eb3',70); C.n('timp',42.4,2.7,'F1',50); C.n('trem',42.4,2.7,['F4','Ab4','B4'],60); C.swell('trem',(C.t(0),84),(C.t(42),84),(C.t(45.1),124))
hit(C,45.2,'F7',100,.25); chrom(C,'tbn',45.7,'F4','F2',2.1,84); C.gliss('xyl',C.t(45.7,0),C.t(47.8,0),'F6','F4',(0,2,4,6,8,10),76,60)
# =================================================================== 11 the flight
C=cue('flight','flight',lv=1.5,swing=.5,fo=.35)
G=lambda b,n,c='Bb',v=78:[(C.n('tuba',b+i*.5,.2,'Bb1' if c=='Bb' else 'F1' if c=='F7' else 'Eb2',v) if i%2==0 else C.stab('tbn.c',b+i*.5,c,.12,52,67,v*.8,3),C.n('drum',b+i*.5,.05,38 if i%2 else 36,v*.6)) for i in range(int(n*2))]
G(0,4); C.seq('xyl',0,'Bb4:.25. D5. F5. D5. Bb4. D5. F5. D5. C5. Eb5. F5. Eb5. C5. Eb5. F5. A5.',82); C.seq('clar',0,'Bb4:.25. D5. F5. D5. Bb4. D5. F5. D5. C5. Eb5. F5. Eb5. C5. Eb5. F5. A5.',74)
G(4,3); C.gliss('clar',C.t(4,0),C.t(6.8,0),'Bb4','Bb6',(10,0,2,3,5,7,9),70,90); C.gliss('str',C.t(4,0),C.t(6.8,0),'Bb3','Bb5',(10,0,2,3,5,7,9),60,84); G(7,3,'F7'); C.gliss('clar',C.t(7,0),C.t(9.6,0),'A6','F4',(5,7,9,10,0,2,3),88,70); C.gliss('xyl',C.t(7,0),C.t(9.6,0),'A6','F4',(5,7,9,10,0,2,3),80,66)
C.seq('tuba',10,'Eb2:.5. Eb2. Bb1. Bb1. Eb2:1.',92); C.seq('tbn',10,'Eb3:.5. G3. Bb3. G3. Eb3:.9',84); G(13,3); C.seq('tpt',13,'F5:.25. F5. F5. F5. D5:.5. F5. Bb5:.9',86); roll(C,16,18.4,30,88); C.n('trem',16,2.4,['F4','A4','Eb5'],70); hit(C,18.5,'Bb6',104,.3,49)
G(19,3); C.gliss('picc',C.t(19,0),C.t(21.8,0),'Bb4','Bb6',(10,0,2,3,5,7,9),70,90); C.gliss('xyl',C.t(19,0),C.t(21.8,0),'Bb4','Bb6',(10,0,2,3,5,7,9),70,86); chrom(C,'tbn',22,'F4','Bb2',1.9,86); C.gliss('clar',C.t(22,0),C.t(23.9,0),'Bb6','Bb4',(10,0,2,3,5,7,9),84,70); hit(C,24.05,'Bb6',100,.3); C.n('timp',24.05,.6,'Bb1',90)
C.seq('mute',33.1,'F4:.17. F4. F4. Bb4:.7',70)
C.pad('slow',35,'F6 Dm7 Gm7:2 C7:2.4',4,53,70,58); C.seq('horn',35,'C4:2.8 A3:1.1 | D4:2 C4:2 | Bb3:1 D4 C4:2.2',68); C.seq('str',35,'C5:2.8 A4:1.1 | D5:2 C5:2 | Bb4:1 D5 C5:2.2',70); C.seq('bass',35,'F2:4 D2 G2:2 C2',60)
C.seq('bsn',51.8,'D3:1 A2:1 D2:1.6',66); C.n('violin',52.8,4.4,'A5',40); C.n('strlo',52.8,4.2,['D3','A3','F4'],46)
# =================================================================== 12 the boxer
C=cue('wed','wed',lv=1,swing=.62,fo=.35)
def rag(b,chs,v=80): two(C,b,chs,'tuba','honky.c',v,50,66,4,1,.24)
RG=['C5:.5 D5 F5 A5 -:.5 F5 A5:1','F#5:.5 A5 D5 F#5 -:.5 A5 F#5:1','G5:.5 B4 D5 G5 -:.5 F5 D5:1']
rag(0,'F6 D7 G7'); C.seq('honky',0,J(RG),92); C.seq('clar.h',0,J(RG),66); C.seq('xyl.x',0,J(RG),50,12); [C.n('drum',i,.1,38,84) for i in range(1,13)]; hit(C,13,'C7',100,.25); chrom(C,'tbn',13.4,'E4','C2',1.7,88); C.n('timp',15.2,.6,'F1',92)
C.seq('oboe',16.8,'A4:.33 G4 F4 E4:.5',50); C.seq('bsn',18.8,'F3:.75 D3:.25 C3:1.2',70)
for i in range(3): C.seq('bsn',22+4*i,('D2:1. A2. D2. A2.','G2:1. D3. G2. D3.','A2:1. E2. A2. C#3.')[i],72); C.seq('pizz',22+4*i,('F4:.5. A4. - - D5:1. -','Bb4:.5. G4. - - D5:1. -','C#5:.5. E5. - - G4:1. -')[i],62)
for i in range(4): C.seq('tuba',34.5+4*i,'D2:1. - A1. -',74+4*i); C.seq('pizz',34.5+4*i,'- F3+A3:1. - F3+A3.',60+3*i); [C.n('drum',34.5+4*i+.5*q,.05,38,24+3*i+(8 if q%2==0 else 0)) for q in range(8)]
C.pad('trem',34.5,'Dm:8 Gm6:4 A7:4.2',4,53,69,52); C.swell('trem',(C.t(34.5),60),(C.t(50.6),122)); chrom(C,'tbn',43.6,'A2','A3',1.4,60); C.gliss('str',C.t(50.6,0),C.t(51.5,0),'A3','A5',(9,11,1,2,4,5,8),70,96)
hit(C,52,'Dm6',104,.2); C.seq('flute',52.8,' '.join(['A5:.25 C6 A5 E6']*2),54); C.seq('cel',52.8,' '.join(['A6:.5 E6']*3),46); chrom(C,'tuba',54.6,'D3','D1',1.3,84); C.n('timp',56,.9,'D1',100); C.n('drum',56,.8,36,100)
block(C,'brass',58.6,'C5:.33. C5. C5. F5:1','F6',96); roll(C,58.5,61,50,70); march(C,61,(),80)
two(C,62,'F6 C7 F6',v=66,cp='tbn.c',dr=1); C.seq('tpt',62,'F5:.5. C5. A4. C5. F5:1. A5. | G5:.5. E5. C5. E5. G5:1. Bb5. | A5:.5. F5. C5. F5. A5:.8',68); C.seq('bsn',74,'C3:.5. F2:1.',74); C.seq('honky',76,'C5:.5. G4:.25. G4. A4:.5. G4:.8.',84); C.stab('honky',78.4,'C7',.2,55,70,88,4); C.stab('honky',79,'F6',.2,55,72,92,4); C.n('tuba',78.4,.2,'C2',86); C.n('tuba',79,.2,'F1',90)
# =================================================================== 13 the film studio
C=cue('thu','thu',lv=.5,swing=.5,fo=.4)
C.pad('trem',0,'Dm:4 Gm6:2 A7:2.6',4,57,74,54); C.seq('violin',0,'A4:.5 D5 F5:1.5 E5:.5 D5:1 | Bb4:.5 D5 G5:1 F5:.5 E5:.8',78); C.seq('honky.c',0,'D3:.5 A3 F4 A3 D3 A3 F4 A3 | G2 D3 Bb3 D3 A2 E3 C#4 E3',58); C.seq('cello',0,'D3:4 G2:2 A2:2.4',56)
for i,c in enumerate(('F6','F#6','G6','Ab6','A6','Bb6','B6','C6')): C.stab('honky',9+.5*i,c,.3,55+i,72+i,72+2*i,4); C.n('xyl',9+.5*i,.1,72+i,68+2*i); C.stab('trem',9+.5*i,c,.5,57+i,72+i,54+3*i,3); C.n('tuba',9+.5*i,.3,(29,30,31,32,33,34,35,36)[i],72)
C.seq('mute',13.1,'F5:.33. F5. F5. A5:.9',80); C.gliss('violin',C.t(15.2,0),C.t(15.95,0),'D5','Eb6',v=62,v1=84); C.seq('bsn',17,'F3:.5. E3. Eb3. D3:.6',70)
C.pad('str',18.7,'F6:2 Dm7:1 Gm7:.7 C7:.6',2,57,74,64); C.seq('violin',18.7,'C5:1.2 A4:.4 D5:.8 C5:.8 | F5:.6 E5:.5',80); C.arp('harp',18.7,'F6:2 Dm7:2.2','0 2 3 4 5 4 3 2',.5,41,50); C.n('pizz',23.05,.2,['B2','F3'],84); C.n('bsn',23.05,.3,'B1',80)
two(C,25.5,'F7:2 Bb6:2 F6:2 C7:2',v=70,dr=1); C.seq('honky',25.5,'F5:.25. Eb5. C5. A4. F5. Eb5. C5. A4. | F5. D5. Bb4. G4. F5. D5. Bb4. G4. | F5. D5. C5. A4. F5. D5. C5. A4. | G5. E5. C5. Bb4. G5. E5. C5. Bb4.',76)
two(C,33.5,'F6:2',v=70); C.seq('clar',33.5,'A5:.25. C6. A5. F5. C5:.5. F5.',72); C.seq('bsn',33.5,'F2:.5. C3. F3. C3.',70); hit(C,36.05,'F6',92,.2)
# =================================================================== 14 the lion, and the lion's shadow
C=cue('fri','fri',lv=.5,swing=.5,fo=.45); two(C,0,'Dm Dm:2 A7:2.5',v=72,dr=1.1,cp='tbn.c'); C.seq('tpt.h',0,'D5:.5. A4:.25. A4. D5:.5. F5. E5:.5. D5. A4:1. | F5:.5. E5:.25. D5. E5:.5. C#5. A4:1.',74); C.seq('clar.h',0,'D5:.5. A4:.25. A4. D5:.5. F5. E5:.5. D5. A4:1. | F5:.5. E5:.25. D5. E5:.5. C#5. A4:1.',62)
C.pad('slow',8.8,'F6:2 C7:2',2,55,69,48); C.seq('clar',8.8,'A4:1 C5:.5 A4 | G4:1 E4:.8',56); C.n('cel',12,1,['F5','A5'],46)
C.n('trem',13.3,2.7,['D3','Ab3','D4'],66); C.swell('trem',(C.t(13.3),50),(C.t(16),122)); C.n('contra',13.3,2.7,'D2',60); [C.n('timp',13.3+.45*i,.3,'D2',44+8*i) for i in range(6)]
hit(C,16.05,'Dm6',104,.5,49); two(C,17,'Dm:2 A7:2.2',v=82,dr=1.2,cp='honky.c'); C.seq('xyl',17,'D5:.25. F5. A5. F5. D5. F5. A5. F5. C#5. E5. G5. E5. C#5. E5. G5.',84); C.seq('clar',17,'D5:.25. F5. A5. F5. D5. F5. A5. F5. C#5. E5. G5. E5. C#5. E5. G5.',74); C.n('tbn',18.75,1.6,['A2','G3','C#4'],92)
C.seq('bsn',21.6,'D2:1. A2. F2. A2. | G2. D3.',66); C.seq('pizz',21.6,'- F3+A3:1. - F3+A3. - Bb3+D4.',56); C.seq('clar',22,'A4:1.5 F4:.5 G4:1 E4:.5 F4 | D4:1.5',56)
C.gliss('harp',C.t(28.4),C.t(28.9),'F4','C6',v=50,v1=66); C.n('pizz',29,.2,['F2','C4'],60); C.n('pizz',30.2,.2,['C2','E3'],58)
for i in range(7): C.stab('honky',31+i,'F6' if i%4<2 else 'C7',.15,55,70,66,4); C.n('tuba',31+i,.25,'F2' if i%2==0 else 'C2',80); C.stab('banjo',31.5+i,'F6' if i%4<2 else 'C7',.15,57,72,60,3)
C.seq('xyl',31,'C5:.25. A4. C5. A4. F5:.5. C5. D5:.25. C5. D5. C5. G4:.5. Bb4. A4:.25. C5. A4. C5. F5:.5. A5.',74); C.seq('clar.h',31,'C5:.25. A4. C5. A4. F5:.5. C5. D5:.25. C5. D5. C5. G4:.5. Bb4. A4:.25. C5. A4. C5. F5:.5. A5.',58)
# =================================================================== 15 read all about him
C=cue('paper','paper',lv=0,swing=.5,fo=.5); roll(C,0,1.8,34,64,38,1/6)
for p,o,v in (('tpt',0,88),('tbn',-12,78)): C.seq(p,.1,'F4:.25. F4. F4. Bb4:.75 D5:.25 F5:.8 | D5:.25 F5:.9',v,o)
C.seq('xyl.h',0,' '.join(['F5:.125. C5.']*16),52); hit(C,5.02,'Bb6',92,.3); two(C,6,'Bb6 F7:2 Bb6:2',v=54,cp='pizz.c',dr=.8); C.seq('xyl.h',6,'D5:.25. D5. F5. D5. Bb4:.5. D5. G5:.25. G5. F5. D5. Bb4:1. | C5:.25. C5. Eb5. C5. A4:.5. C5. | Bb4:.25. D5. F5. D5. Bb4:.5.',56)
C.pad('slow',14.4,'Dm:4 Gm6:3 A7:2.2',4,50,67,50); C.seq('clar',14.4,'A4:1.5 F4:.5 Bb4:1 A4:.9',58)
for i,n in enumerate('D4 C4 Bb3 A3 G3'.split()): C.n('pizz',18+i,.4,nn(n),72); C.n('pizz',18+i,.4,nn(n)-12,68); C.n('xyl',18+i,.1,nn(n)+24,54)
for i in range(5): C.n('xyl',24+i,.1,'A5' if i%2==0 else 'E5',58-4*i); C.n('pizz',24+i,.2,'A2' if i%2==0 else 'E2',68-5*i); C.n('drum',24+i,.05,76 if i%2==0 else 77,48-5*i)
C.n('contra',26.6,3,'A1',44); C.n('trem',26.6,3,['E3','Bb3'],36)
# =================================================================== 16 rain
C=cue('sat','sat',lv=0,swing=.62,fo=.4); C.n('cel',.1,1.2,['D5','F5'],36); C.n('vib',2.9,2.4,['D4','F4','A4','C5'],44); C.n('bass',2.9,2,'D2',58); C.n('vib',5,1.6,['G3','Bb3','D4','F4'],42); C.n('bass',5,1.4,'G2',56)
BL='Dm7:2 Gm7:1 Dm7:1 Gm7:4 A7:3'; chop(C,7.6,BL,'jg',38); C.pad('pno',7.6,BL,4,53,67,46); brushes(C,7.6,11,34); [C.n('ub',7.6+i,.9,n,68) for i,n in enumerate('D2 F2 G2 A2 Bb2 G2 D2 G2 A2 E2 A1'.split())]
C.seq('mute',7.6,'A4:1.5 F4:.5 Bb4:1 A4:1 | D5:1.5 Bb4:.5 A4:1 G4:1 | E4:.33 G4:.33 Bb4:.34 A4:1.7',70)
C.pad('str',18.62,'Gm:1.3 D7:1.2',1.3,55,74,72); C.gliss('harp',C.t(18.6),C.t(19.0),'G3','G5',(7,9,10,0,2,3,5),52,70)
C.seq('tpt.h',21.35,'C5:.25. F5. A5. A5:.17. A5. A5. F5:.25. A5. C6:.3.',70); [C.n('drum',21.35+q,.05,38,50) for q in (0,.33,.5,.83,1,1.33,1.5)]; C.n('pizz',21.35,.2,'F2',70); C.n('pizz',22.35,.2,'F2',70)
C.n('violin',23.4,4.2,'A5',44); C.n('trem',23.4,4.2,['D3','Bb3'],40); C.seq('flute',24.2,'D5:1 C5:.5 Bb4:1.6',50); C.n('contra',23.4,4.2,'G1',50)
# =================================================================== 17 an empty stool
C=cue('stool','stool',lv=0,swing=.62,fo=.4); [C.n('ub',i,.9,n,62) for i,n in enumerate('D2 A1 D2 F2 G2'.split())]; C.pad('pno',0,'Dm7:4 Gm7:1.4',4,53,67,42); C.seq('mute',.4,'F4:1.5 D4:.5 A4:1 F4 | D4:1',52)
C.pad('slow',5.5,'F6:2 C7:2 Dm7:3',4,53,69,52); C.seq('oboe',5.5,'A4:1.5 F4:.5 G4:1 E4 | F4:2.6',60); C.seq('bass',5.5,'F2:2 C2 D2:2.6',56)
C.arp('cel',12.6,'Gm7:3.4 C7:3.4','0 2 3 4 3 2',.5,58,44); C.pad('slow',12.6,'Gm7:3.4 C7:3.4',4,53,69,48); C.seq('clar',13.8,'D4:.5 F4:1.6 -:.6 E4:.5 G4 Bb4:1.8',48)
C.gliss('harp',C.t(19.6),C.t(22.5),'C3','C6',(0,2,4,6,8,10),44,66); C.gliss('cel',C.t(21.4),C.t(23.6),'C5','C7',(0,2,4,6,8,10),46,38); C.n('slow',19.6,5.4,['Bb3','D4','E4','G#4'],50); C.gliss('vib',C.t(22.4),C.t(25),'G#5','E4',(0,2,4,6,8,10),42,30)
# =================================================================== 18 six years old: the tune, whole, for the first time
C=cue('six','six',lv=0,swing=.56,fo=.6); C.pad('slow',0,'F6:4 Bb6:2 C7:2',4,53,69,44); C.seq('cel',.5,'C6:1 A5:.5 F5 G5:1 A5 | F5:.5 D5 G5:1 E5:1',40); C.n('bass',0,3,'F2',46); C.n('bass',4,1.8,'Bb2',46); C.n('bass',6,1.8,'C2',46)
C.n('glock',7.95,1.4,'C6',46); C.arp('harp.h',8,'F6 F6 Dm7 Dm7 Gm7 Gm7:2 C7:2 F6','0 2 3 4 3 4 3 2',.5,41,46); C.pad('slow',8,'F6 F6 Dm7 Dm7 Gm7 Gm7:2 C7:2 F6:3',4,53,67,42)
C.seq('mbox',8,MB[0],84); C.seq('mbox',16,MB[2],84); C.seq('vib.c',12,MB[1],50,-12); C.seq('clar',12,MB[1],66,-12); C.seq('vib.c',20,MB[3],50,-12); C.seq('clar',20,MB[3],68,-12)
C.seq('clar',24,'Bb3:1.5 G3:.5 D4:1 Bb3:1',66); C.seq('mbox',28,'Bb4:1.5 G4:.5 D5:1 E5:1 | F5:2',82); C.n('cel',32,2,['A5','C6'],40); C.n('clar',33.2,1.8,'F4',52); C.n('mbox',34.3,1.4,'F6',50)
# =================================================================== 19 he left his soup
C=cue('soup','soup',lv=1,swing=.6,fo=.35); C.gliss('xyl',C.t(2.9,0),C.t(4.4,0),'F4','F6',(0,2,4,6,8,10),60,90); C.n('trem',0,2.8,['A3','C4','F4'],50); roll(C,2.9,4.4,30,80); hit(C,4.5,'C7',98,.2); two(C,5,'F6:4',v=78,cp='banjo+honky.c',dr=1.2); C.seq('clar',5,'C6:.25. A5. C6. A5. F5:.5. A5. C6:.25. A5. C6. A5. F5:.5.',80); C.seq('xyl',5,'C6:.25. A5. C6. A5. F5:.5. A5. C6:.25. A5. C6. A5. F5:.5.',72)
C.seq('mute',10.4,'A4:.9 Ab4:.9 G4:2.2',62); C.n('pizz',14.5,.3,['C2','G2'],56); C.pad('slow',16,'F6:4 C7:2 F6:3',4,53,69,52); C.seq('clar',16,'A4:1.5 C5:.5 D5:1 C5 | Bb4:1 G4 A4:2',62); C.n('bass',16,3,'F2',56); C.n('bass',20,1.8,'C2',54); C.n('bass',22,2,'F2',54); C.n('glock',22,1,'C6',40)
# =================================================================== 20 the wall
C=cue('wall','wall',lv=0,swing=.56,fo=.7,hall=1.2); C.n('contra',.4,5.6,'D2',46); C.pad('slow',.4,'Dm7:3.6 Gm6:1 Dm7:1.5',6,53,67,42); C.seq('violin',2,'A4:1.5 F4:.5 Bb4:1 A4:1.4',48)
C.pad('slow',6.5,'Bb6:3 F6/A:3',3,53,67,46); C.seq('contra',6.5,'Bb1:3 A1:2.6',44); C.seq('oboe',10.4,'D4:.5 F4:1.5',44); C.n('vib',12.7,1.6,['D4','A4'],40); C.n('pizz',15,.2,'F2',50); C.n('pizz',16.6,.2,'C2',46); C.n('vib',17,1.4,['Bb3','F4'],38)
C.seq('bsn',19,'F2:1. C2. F2. C2. | F2.',54); C.stab('pizz.c',20,'F6',.2,53,66,48,3); C.stab('pizz.c',22,'F6',.2,53,66,48,3); C.seq('mute.h',21.9,'F4:.17. F4. F4. Bb4:.5',50); C.n('pizz',24.95,.3,['F2','C4'],56); C.n('cel',26.3,.7,['A5','C6'],36); C.seq('bsn',27.1,'D2:.8. A2. D2.',50)
C.pad('slow',30,'Gm7:2.6 C7:2.6',2.6,53,67,48); C.seq('cello',30.4,'D3:1.4 C3:.6 | Bb2:2.2',56); C.n('vib',32.7,2,['E4','G4','Bb4'],36); C.seq('mute',36.25,'C5:.12. C5. F5:.35.',62); C.n('banjo',36.5,.3,['A3','C4','F4'],52); C.seq('cel',37,'A5:.5 F5 C5:1',34)
C.n('slow',39.2,2.8,['D3','A3','F4'],48); C.n('contra',39.2,2.8,'D2',44); C.n('vib',41.4,1.2,'A4',34)
C.arp('harp.h',42.5,'F6:3 Dm7:3.5','0 2 3 4 3 2',.5,41,38); C.pad('slow',42.5,'F6:2.9 Dm7:3.8 C7:3.7',4,53,67,46); C.seq('mbox',42.8,'C5:.75 A4:.25 D5:.5 C5:1.6 | F5:.75 D5:.25 C5:.5 A4:1.2',62); C.seq('clar',46,'F4:.75 D4:.25 C4:.5 A3:1.2',52); C.seq('violin',49.4,'G4:.5 Bb4 D5:1 C5:1.6',62); C.n('bass',49.2,3,'C2',50)
C.n('slow',53,2.2,['F3','Bb3','D4'],46); C.n('slow',55.2,2.4,['G3','A3','C#4'],46); C.seq('cello',53,'Bb2:2.2 A2:2.2',52); C.n('slow',57.6,6.4,['E3','A3','D4'],44); C.n('slow',64,1.8,['E3','A3','C#4'],44); C.n('contra',57.6,8,'A1',46); C.seq('mbox',58.7,'C5:.55 A4:.3 D5:.5',40)
C.seq('cello',61.3,'C4:1.1 A3:.6 D4:1 C#4:2',66)
# =================================================================== 21 about a minute of sun
C=cue('sunset','sunset',lv=1,swing=.56,fo=.6,hall=1.2); C.pad('str',0,'Bb6:3.4 F6/A:3.1 Gm7:3.8 C7sus4:3 C7:3',3.4,53,70,50); C.seq('contra',0,'Bb1:3.4 A1:3.1 G1:3.8 C2:6',52); C.arp('harp.h',0,'Bb6:3.5 F6/A:3 Gm7:3.8 C7sus4:3','0 2 3 4 3 2',.5,43,40); C.seq('cello',1,'D4:1.6 C4:.5 F4:2.6 | -:1 G3:1 Bb3:1 | D4:1.6',52); C.seq('clar',10.6,'C4:.75 D4:.25 F4:1 G4 | E4:1 C4:1.6',50)
C.n('violin',16.4,6.4,'A5',42); C.n('trem',16.4,6,['D4','G#4'],34); C.n('contra',16.4,6,'D2',46); C.seq('cel',17,'A5:1 F5:.6 D5:1.4',34); C.seq('cello',22.6,'A2:1.5 F2:.5 Bb2:1 A2:2.4',58); C.n('slow',24.6,1,['F3','Bb3','D4'],46); C.n('slow',25.6,2.2,['F3','A3','D4'],46)
for i in range(10): C.n('pizz',28+.5*i,.2,('F2','C3')[i%2],54+4*i); C.n('drum',28+.5*i,.05,42,24+3*i)
C.pad('trem',28,'Bb6:2 C7:3',2,55,72,56); C.swell('trem',(C.t(28),58),(C.t(33),127)); C.n('timp',31.6,1.4,'C2',62); C.swell('timp',(C.t(31.6),50),(C.t(33),120)); C.gliss('harp',C.t(32.2),C.t(33),'C4','F6',v=60,v1=90); C.gliss('str',C.t(32.4),C.t(33),'C4','C5',v=60,v1=90)
W=['C5:1.5 A4:.5 D5:1','F5:1.5 D5:.5 C5:1']; C.seq('str',33,W[0],100); C.seq('horn.h',33,W[0],84,-12); C.seq('mbox',33,W[0],96); C.seq('glock.h',33,W[0],56,12); C.pad('strlo',33,'F6:3 Dm7:3',3,48,64,76); C.n('contra',33,2.9,'F1',84); C.n('contra',36,2.9,'D2',80); C.n('bass',33,2.8,'F2',80); C.n('bass',36,2.8,'D2',78); C.n('orch',33,3,57,50); C.n('timp',33,1.4,'F2',80); C.arp('harp',33,'F6:3 Dm7:3','0 2 3 4 5 4',.5,41,64)
C.seq('clar',36,W[0],88,-12); C.seq('tsax.h',36,W[0],70,-12); C.seq('mbox',36,W[1],70,-12); C.n('str',36,2.6,['A4','D5'],64)
for i,n in enumerate(('Bb4','A4','G4','F4')): C.n('pizz',38.9+.2*i,.15,n,72-5*i)
C.n('contra',39.8,3,'Bb1',50); C.n('slow',39.8,3,['Db3','F3','G3'],44); C.n('pizz',41.1,.3,'Bb1',58)
# =================================================================== 22 in the dark
C=cue('dark','dark',lv=.5,swing=.56,fo=.3,hall=1.2); C.n('contra',.2,8,'Bb1',30)
for b,n in ((1,'F5'),(1.5,'D5'),(3.6,'C5'),(5,'F5'),(6.4,'D5')): C.n('pizz',b,.12,n,50); C.n('xyl',b,.08,nn(n)+12,38)
C.gliss('harp',C.t(8.3),C.t(8.7),'F4','F6',v=50,v1=70); C.n('cel',8.6,2,['A5','C6','F6'],56); C.n('slow',8.6,6,['F3','C4','A4'],48); C.seq('cel',9.2,CLERK,44); C.n('pizz',12.7,.2,'F2',50); C.n('pizz',14.1,.2,'F2',50); C.n('vib',14.1,1.4,['F4','A4','C5'],38)
hit(C,15.82,'F6',84,.25,0); C.seq('mute',16.15,'C5:.12. C5. F5:.6',66); C.n('glock',16.4,1,'F6',46)
C.pad('str',17.6,'F6:4 Dm7:4',4,53,70,56); C.seq('violin',17.6,'C5:1.5 A4:.5 D5:1 C5:1',78); C.seq('mbox',17.6,'C5:1.5 A4:.5 D5:1 C5:1',58); C.seq('clar',21.6,'C4:1.5 A3:.5 D4:1 C4:1',84); C.seq('tsax.h',21.6,'C4:1.5 A3:.5 D4:1 C4:1',62); C.arp('harp.h',17.6,'F6:4 Dm7:4','0 2 3 4 5 4 3 2',.5,41,50); C.n('bass',17.6,3.6,'F2',62); C.n('bass',21.6,3.6,'D2',62)
C.n('slow',25.6,3,['Bb3','D4','E4','G4'],46); C.n('bass',25.6,2.8,'C2',56); C.n('glock',21.4,1.2,'C6',40)
C.n('drum',28.95,.05,37,60); [C.n('drum',29+.167*i,.05,(38,38,45,45,43,43)[i],64+6*i) for i in range(6)]; C.gliss('xyl',C.t(29,0),C.t(29.95,0),'C5','C7',v=70,v1=96)
# =================================================================== 23, 24 the band at the end of the pier: far away, then behind a door
def chorus(C,b0,bars,v=84,fill=1,shout=0,lite=0):   # sixteen bars of the tune for the whole band
    for k,i in enumerate(bars):
        b=b0+4*k; c=CB[i]; nx=CB[bars[k+1]].split()[0] if k+1<len(bars) else 'F6'
        walk(C,b,c+' ' if False else c,v=v*.98); chop(C,b,c,v=v*.62); ride(C,b,4,v*.6)
        if i in(6,7,14,15): block(C,'brass',b,MB[i],c,v,0); block(C,'sax',b,MB[i],c,v*.86,-12,2)
        elif i%2==0:
            block(C,'brass',b,MB[i],c,v,0)
            if not lite: [C.stab('sax',b+q,c.split()[0].split(':')[0],.25,55,69,v*.7,3) for q in (.5,2.5)]
        else:
            block(C,'sax',b,MB[i],c,v*.98,-12,3); C.seq('clar',b,MB[i],v*.62,0 if shout else -12)
            if not lite: [C.stab('brass.c',b+q,c.split()[0].split(':')[0],.25,60,74,v*.7,3) for q in (1,3)]
        if not lite: C.stab('honky.c',b+1.5,c.split()[0].split(':')[0],.3,60,76,v*.7,4); C.stab('honky.c',b+3.5,c.split()[-1].split(':')[0],.3,60,76,v*.66,4)
C=cue('pier','run',bpm=184,lv=-1.5,fi=.6,fo=.3,fx='pier'); chorus(C,0,list(range(16)),84); walk(C,64,'Dm7 G7 Gm7 C7'); chop(C,64,'Dm7 G7 Gm7 C7',v=52); ride(C,64,14,50); block(C,'sax',64,'A4:1.5 F4:.5 D5:1 A4:1 | B4:1.5 G4:.5 D5:1 B4:1 | Bb4:1 D5 F5 D5 | E5:.5. E5. G5:1.','Dm7 G7 Gm7 C7',80,-12); C.end=80*60/184
C=cue('run','run',12,bpm=184,swing=.62,lv=2,fo=.12)   # on top of the far band, bar for bar
for i in range(1,20): C.n('drum',i,.1,(45,43,41,43)[i%4],56+2.1*i); C.n('drum',i,.1,36,50+2*i); C.n('drum',i+.5,.06,38,30+2*i) if i>7 else 0
walk(C,0,'C7 F6 F6 F6 F7',v=88); chop(C,8,'F6 F6 F7',v=50)
for b,t,o,v in ((4,'C5',-12,70),(8,'C5',-12,76),(12,'C5',0,82),(16,'Eb5',0,90)): r_=f"{t}:.5. {t}. {'A4' if t=='C5' else 'C5'}:.5 {t}:1.5> -:1"; C.seq('sax',b,r_,v,o-12); C.seq('clar',b,r_,v-8,o)
C.gliss('xyl',C.t(17,0),C.t(19.7,0),'F4','F6',v=60,v1=94); C.gliss('clar',C.t(18,0),C.t(19.7,0),'C5','A6',v=70,v1=94); hit(C,20,'F7',96,.22)
C=cue('coat','coat',lv=-1,fo=.12,fi=.02); C.n('pizz',4.2,.2,'F2',64); C.n('cel',7.6,1.2,['A5','D6'],44); C.n('timp',11.7,.4,'F2',56); C.n('pizz',14.9,.2,'C3',60)
C.gliss('harp',C.t(15),C.t(16),'C4','C6',v=50,v1=80); C.gliss('clar',C.t(16,0),C.t(17.95,0),'F4','F6',v=70,v1=100); roll(C,16,18,40,98,38,1/8); C.gliss('tbn',C.t(17,0),C.t(17.95,0),'C3','C4',(0,2,4,5,7,9,10),70,96)
# =================================================================== 25 the dance
C=cue('dance','dance',lv=4,fo=.5); hit(C,0,'F6',92,.4); chorus(C,0,(0,1,2),80,lite=1); walk(C,12,'Dm7:2',v=80); ride(C,12,2,50); C.seq('brass',12,'F5:1.5 D5:.5',78)
for b,ns in ((14.55,('F#2','C3','F3')),(20.45,('E2','Bb2','E3','G#3'))): C.n('tbn',b,.7,list(ns),104); C.n('tuba',b,.6,'F#1' if b<15 else 'E1',104); C.n('sax',b,.5,['B4','C5','F#5'],92); C.stab('honky',b,'Cdim',.5,48,64,92,5)
walk(C,16,'Gm7',v=74); ride(C,16,4,46); C.seq('sax',16,'Bb4:1.5. G4:.5. D5:1. Bb4:1.',70,-12); C.n('drum',20.5,2,49,108); C.n('drum',20.5,1.4,57,96); C.n('drum',20.5,.3,36,110)
C.seq('clar',22,'E5:.33 Eb5 D5 Db5:.6',52); C.n('drum',24,.05,37,40); C.n('drum',26,.05,37,40); C.n('drum',25,.1,44,70); C.n('drum',27,.1,44,74)
C.n('drum',27.5,.05,38,60); two(C,28,'F6 Dm7 Gm7:2 C7:2',v=60,bp='',cp='honky.c',dr=0); walk(C,28,'F6 Dm7 Gm7:2 C7:2',v=78); ride(C,28,11,46); C.seq('clar',28,'- C5:.5. A4. D5:1. C5. | - F5:.5. D5. C5:1. A4. | - Bb4:.5. G4. D5:1.',62)
roll(C,38,40,60,112,38,1/4); C.gliss('clar',C.t(38.4,0),C.t(39.9,0),'F4','F6',v=80,v1=104); C.gliss('tpt',C.t(39,0),C.t(39.95,0),'C5','A5',v=80,v1=100)
B0=40; C.n('drum',40,1.5,49,112); C.n('drum',40,1.2,57,96); C.n('drum',40,.2,36,112); chorus(C,B0,(0,1,2,3,4,5,6),96,shout=1)
b=B0+28; walk(C,b,'F6',v=92); ride(C,b,4,54); block(C,'brass',b,'C5:.45.','F6',104); block(C,'sax',b,'C5:.45.','F6',90,-12); C.seq('xyl',b+.5,'A5:.5. C6. F6. D6:1. C6.',84); [C.n('drum',b+q,.08,(38,45,38,43,41)[i],88+4*i) for i,q in enumerate((1.5,2,2.5,3,3.5))]; C.n('drum',b+4,1.2,49,104)
chorus(C,72,(8,),96,shout=1); C.n('drum',72,1.2,55,100)
# the band stops and stares; only the feet and the high hat go on
hit(C,76,'F6',100,.2); [C.n('drum',76+i,.1,44,72) for i in (1,3)]; [C.n('drum',76+q,.05,k,86) for q,k in ((.66,76),(1,77),(1.66,76),(2,77),(2.33,77),(2.66,76),(3,77),(3.66,76))]
chorus(C,80,(10,11,12),98,shout=1); C.n('drum',80,1.2,49,104)
b=92; walk(C,b,CB[13],v=94); chop(C,b,CB[13],v=60); ride(C,b,4,56); block(C,'sax',b,MB[13],CB[13],96,-12); block(C,'brass.h',b,MB[13],CB[13],96); C.seq('clar',b,MB[13],80); C.n('drum',b,1.,55,100)
for i in (14,): b=96; walk(C,b,CB[i],v=98); chop(C,b,CB[i],v=62); ride(C,b,4,60); block(C,'brass',b,MB[i],CB[i],104); block(C,'sax',b,MB[i],CB[i],96,-12); C.seq('clar',b,MB[i],92,12); C.seq('xyl',b,MB[i],84,12); C.n('drum',b,1.2,49,110)
b=100; walk(C,b,'F6:2 C7:2',v=98); ride(C,b,4,60); block(C,'brass',b,'F5:.5. D5. F5. A5:1. G5:.5. A5:1.','F6:2.5 C7:1.5',106); block(C,'sax',b,'F5:.5. D5. F5. A5:1. G5:.5. A5:1.','F6:2.5 C7:1.5',96,-12); C.seq('xyl',b,'F5:.5. D5. F5. A5:1. G5:.5. A5:1.',84,12); roll(C,101.5,104,70,116,38,1/4)
C.n('brass',104,3.6,['A4','C5','D5','F5','A5','C6'],106); C.n('sax',104,3.6,['C4','D4','F4','A4'],98); C.n('clar',104,3.6,'F6',84); C.n('tuba',104,3.6,'F1',106); C.stab('honky',104,'F6',3.4,48,77,96,6); C.n('drum',104,3,49,116); C.n('drum',104,3,57,104); C.n('drum',104,.3,36,116); roll(C,104.2,107.8,44,96,38,1/6)
C.gliss('xyl',C.t(104.3,0),C.t(107,0),'F5','F7',v=70,v1=90); hit(C,108,'F6',112,.22,49); C.end=109.6*60/184
# =================================================================== 26 an agreement
C=cue('deal','deal',lv=.5,fo=.4); two(C,0,'F6 F6',v=68,cp='banjo+honky.c'); C.seq('clar',0,MB[0],76); C.seq('tsax',4,MB[1],72,-12); two(C,8,'Dm7 G7:1',v=66,cp='banjo+honky.c'); C.seq('clar',8,'F5:1.5. D5:.5. C5:1. A4:.7',70); C.seq('bsn',9.4,'F3:.5. D3.',60)
two(C,13,'Gm7:2 C7:2',v=66,cp='banjo+honky.c'); C.seq('clar',13,'Bb4:.5 D5 F5 D5 E5:1 G5:.8',70); C.seq('tsax',13,'G4:.5 Bb4 D5 Bb4 C5:1 E5:.8',62,-12)
C.seq('horn',17,'Bb2:.5. F3. Bb3:.9',84); C.seq('picc',17,'F5:.25. F5. Bb5. F5. D5:.5. F5.',58); C.n('tuba',17,.4,'Bb1',80); C.n('tuba',18,.4,'F1',78)
C.seq('tpt',19,'F5:.25 E5 F5 D5 Bb4:.5. F4.',84); two(C,19,'Bb:2',v=80,cp='tbn.c'); C.n('drum',19,.5,49,60)
C.pad('str',21,'Gm:1 D7:1',1,55,74,76); C.arp('harp',21,'Gm:1 D7:1','0 2 4 5',.25,43,60)
C.n('trem',23,1.6,['D3','Ab3','D4'],74); C.n('tbn',23,.5,['D3','A3'],84); C.seq('tuba',23.5,'D2:.5. C#2. D2.',84); roll(C,25,26.3,40,86); C.n('drum',26.4,.5,55,70)
two(C,26.4,'C7:.6',v=60); two(C,29,'F6:4',v=60,cp='banjo+honky.c'); C.seq('clar',29,'C5:.75 A4:.25 D5:.5 C5:.5',74); C.seq('tsax',31,'C5:.75 A4:.25 D5:.5 C5:.5',74,-12); two(C,33,'C7:1 F6:1',v=66,cp='banjo+honky.c'); C.seq('honky',33,'E5:.33. E5. E5. F5:.5.',80); C.seq('honky',33,'Bb4:.33. Bb4. Bb4. A4:.5.',76); C.seq('bsn',35,'C3:.4. F2:.5.',78)
# =================================================================== 27 another letter
C=cue('letter','letter',lv=.5,fo=.5)
for i in range(7): C.n('xyl',i,.1,'C6' if i%2==0 else 'G5',58); C.n('pizz',i,.2,'F3' if i%2==0 else 'C3',68); C.n('drum',i,.05,76 if i%2==0 else 77,48); C.n('drum',i+.5,.05,70,24)
C.seq('clar',1.5,'- C5:.5. A4. D5:1. C5.',54); C.seq('xyl.h',7.35,'A5:.125 C6 A5 C6 A5 C6 A5 C6',58); hit(C,7.35,'F6',70,.3,0); two(C,8,'F6:4',v=56,dr=.6); C.seq('mute',8,'C5:.75. A4:.25. D5:.5. C5.',64); C.seq('clar',10,'C4:.75. A3:.25. D4:.5.',66)
[(C.n(p,b,d,n,v)) for b,d,v in ((11.9,.3,86),(12.4,.7,92)) for p,n in (('bsn','D2'),('tbn',['Ab2','F3']),('pizz',['D2','D3','B3']),('timp','D2'))]; C.n('trem',12.6,3,['A2','F3','B3'],46); C.n('xyl',13.2,.1,'E5',50)
C.pad('slow',16.2,'F6:4',4,57,72,56); C.seq('clar',19.7,'C5:.33 A4:.17 D5:.5 C5:.5',68); C.n('bass',16.2,1.8,'F2',58); C.n('bass',18.2,1.8,'C2',56)
steel(C,21.1,((0,'A4',.7),(.7,'C5',.5),(1.2,'D5',.5),(1.7,'C5',2.)),.10); ukes(C,21,'F6:4',58); C.n('bass',21,1.8,'F2',58); C.n('bass',23,1.8,'C2',56)
C.n('pizz',26.3,.2,['F2','A3','C4'],60); C.n('pizz',28.8,.2,['C2','G3','Bb3'],60); C.gliss('xyl',C.t(28.1,0),C.t(29.9,0),'F6','F4',v=66,v1=50); hit(C,30.02,'F6',86,.3); C.seq('glock',31.5,'F6:.25 A6 C7:1.2',50); C.seq('clar',30.6,'C5:.5. A4. D5:1. C5:1.',62); C.n('tuba',32.1,.4,'F1',66)
# =================================================================== 28 the beach: the second half of the tune, and the echo is a little early
C=cue('beach','beach',swing=.6,lv=1.5,fo=.8,hall=1.1); BC='F6 Bb6:2 C7:2 F6 F6 F7 F7 Gm7:2 C7:2 Bb6:2 Bbm6:2 F6:2 C7:2 F6:4'; ukes(C,0,' '.join(BC.split()[:-1]),60)
for b,n in ((0,'F2'),(2,'C2'),(4,'Bb2'),(6,'C2'),(8,'F2'),(10,'C2'),(12,'F2'),(14,'C2'),(16,'F2'),(18,'C2'),(20,'Eb2'),(22,'A2'),(24,'G2'),(26,'C2'),(28,'Bb2'),(30,'Db2'),(32,'C2'),(34,'C2'),(36,'F2'),(38,'C2')): C.n('bass',b,1.8,n,66)
q=lambda i,b0:[(b0+o,NAME[m],d) for o,d,m,_ in notes(MB[i])]
NAME={i:('C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B')[i%12]+str(i//12-1) for i in range(128)}
steel(C,0,[(4.5,'F5',.5),(5,'E5',.5),(5.5,'D5',.5),(6,'C5',1.6)],.10); steel(C,8,q(8,0),.13); C.seq('clar',12,MB[9],74,-12); steel(C,16,q(10,0),.13); C.seq('clar',20,MB[11],76,-12)
C.pad('slow',8,'F6 F6 F7 F7 Gm7:2 C7:2',4,53,69,50); C.n('vib',24,1.6,['F4','Bb4','D5'],40); C.n('clar',25.8,.5,'D4',84); C.n('tsax.h',25.8,.5,'D4',70); steel(C,26.4,((0,'D5',1.1),),.13)
steel(C,28,[(0,'D5',1.5),(1.5,'Bb4',.5),(2,'F5',1),(3,'Db5',1),(4,'C5',1.5),(5.5,'A4',.5),(6,'G5',1),(7,'E5',1),(8,'F5',3.4)],.14)
C.seq('clar',28,'D4:1.5 Bb3:.5 F4:1 Db4:1 | C4:1.5 A3:.5 G4:1 E4:1 | F4:3.4',80); C.pad('str',28,'Bb6:2 Bbm6:2 F6/C:2 C7:2 F6:3.6',2,55,74,66); C.pad('strlo.c',28,'Bb6:2 Bbm6:2 F6/C:2 C7:2 F6:3.6',2,48,62,58); C.arp('harp.h',28,'Bb6:2 Bbm6:2 F6:2 C7:2 F6:3','0 2 3 4 5 4',.5,43,52)
strum(C,36,'F6',62,0,2.4); strum(C,38,'F6',50,0,1.1); C.seq('glock',36.5,'C6:.5 F6 A6:2',38)
# =================================================================== 29 credits
C=cue('credits','credits',lv=2.5,fo=.2); C.n('drum',0,1.4,49,100)
for i in range(7):
    b=4*i; c=CB[i]; two(C,b,c,v=84,cp='banjo+honky.c',dr=1.1)
    if i==6: block(C,'brass',b,MB[6],c,94); block(C,'sax',b,MB[6],c,86,-12)
    elif i%2==0: block(C,'brass',b,MB[i],c,92); C.seq('xyl.h',b,MB[i],66,12)
    else: block(C,'sax',b,MB[i],c,92,-12); C.seq('clar',b,MB[i],70)
two(C,28,'F6:2 D7:1',v=80,cp='banjo+honky.c',dr=1.1); block(C,'brass',28,'C5:1.5. C5:.5. F#5:.8','F6:2 D7:1',92)
for b,n,c in ((31.2,'G4','Gm7'),(31.6,'A4','Gm7'),(32.0,'Bb4','Gm7'),(32.5,'C5','C7'),(32.9,'D5','C7'),(33.3,'E5','C7')): C.n('pizz',b,.2,[nn(n),nn(n)-12],88); C.n('xyl',b,.1,nn(n)+12,78); C.n('drum',b,.05,76,60)
roll(C,33.3,34,50,96,38,1/8); C.n('brass',34,1.5,['A4','C5','D5','F5','A5'],100); C.n('sax',34,1.5,['C4','D4','F4','A4'],92); C.n('tuba',34,1.4,'F1',100); C.stab('honky',34,'F6',1.4,48,77,92,6); C.n('drum',34,1.8,49,108); C.n('drum',34,.3,36,108)
C.n('bsn',36,.25,'C2',92); C.n('tuba',36,.25,'C2',88); C.n('pizz',36,.2,['C2','C3'],86); C.n('xyl',36.45,.1,'F6',96); C.n('pizz',36.45,.2,['F4','A4','C5'],94); C.n('banjo',36.45,.3,['F4','A4','C5'],84)
# =================================================================== playing it
REF=-20.5
def lpf(x,f): return sosfilt(butter(3,f,'low',fs=SR,output='sos'),x,axis=0)
def pier(y,at):   # the band is a long way off, comes closer while he runs, waits behind a door, and then the door opens
    n=len(y); t=np.arange(n)/SR-.5; X=lambda sc,b:SC[sc]['t0']+b*60/SC[sc]['bpm']-at; r=X('run',12.5); e=X('run',22); o=X('coat',15.6); z=X('coat',17.6)
    far=lpf(sosfilt(butter(2,260,'high',fs=SR,output='sos'),y,axis=0),1500); door=lpf(y,1500); I=ir(2.6,2.8,31,.03,2600); I2=ir(1.0,1.1,32,.012,2600)
    F=np.stack([fftconvolve(far[:,c],I[:,c])[:n] for c in (0,1)],1)*.55+far*.5; D=door+np.stack([fftconvolve(door[:,c],I2[:,c])[:n] for c in (0,1)],1)*.35
    u=np.clip((t-r)/(e-r),0,1)[:,None]; w=np.clip((t-o)/(z-o),0,1)[:,None]**1.5; g=10**((-9+5*u)/20); mid=F*(1-u)+D*u; return mid*g*(1-w)+y*w*10**(-1/20)
def one(k):
    C=CU[k]; d,w=C.play(None); I=ir(1.6 if C.room=='hall' else .8); y=d.copy()
    for c in range(2): y[:,c]+=fftconvolve(w[:,c],I[:,c])[:len(y)]*.8
    ends=[e[0]+e[1] for p in C.ev for e in C.ev[p]]+[t+len(x)/SR for t,x,_ in C.extra]; last=max(ends); e=int(((C.end if C.end else last+C.fo+.9)+.5)*SR); L=lufs(y[:e]); y*=10**((REF+C.lv-L)/20)
    if C.fx=='pier': y=pier(y,C.at)
    a=int(.5*SR); f=max(1,int(C.fi*SR))
    if C.fi>.05: y[:a]*=0; y[a:a+f]*=np.linspace(0,1,f)[:,None]
    if C.end: y=y[:e+int(.08*SR)]; k0=min(len(y),e); y[k0:]*=np.linspace(1,0,len(y)-k0)[:,None]
    else: y=y[:min(len(y),e+int(1.6*SR))]; a=int((last+.5+min(.25,C.fo*.4))*SR); m=len(y)-a; y[a:]*=np.exp(-np.arange(m)/SR*(2.2/(C.fo+.35)))[:,None]*np.linspace(1,0,m)[:,None]**.5
    return k,y.astype(np.float32),L,C.info
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import time; t0=time.time(); only=set(sys.argv[1:]); N=int((DUR+3)*SR); out=np.zeros((N,2),np.float32); st={}; ks=[k for k,c in enumerate(CU) if not only or c.name in only]
    with ProcessPoolExecutor(4) as ex:
        for k,y,L,inf in ex.map(one,ks):
            C=CU[k]; i=int((C.at-.5)*SR); j=max(0,-i); y=y[j:]; i+=j; m=min(len(y),N-i); out[i:i+m]+=y[:m]; st[C.name]=(round(C.at,2),round(L,1),inf)
    if only: a=min(CU[k].at for k in ks); z=max(CU[k].at+(CU[k].end or 40) for k in ks); sf.write('audio/music_part.wav',out[int(max(0,a-1)*SR):int((z+3)*SR)],SR,subtype='FLOAT'); print({k:v[:2] for k,v in st.items()},'part starts at',round(max(0,a-1),2),'took',round(time.time()-t0,1)); sys.exit()
    sf.write('audio/music.wav',out,SR,subtype='FLOAT'); json.dump({k:[v[0],v[1],{a:float(b) for a,b in v[2].items()}] for k,v in st.items()},open('audio/.band/info.json','w')); print(len(ks),'cues',round(time.time()-t0,1),'s, peak',round(float(abs(out).max()),2),'LUFS',round(lufs(out),1))
