"""A small sequencer: write parts in beats, play them on sampled instruments (FluidSynth + FluidR3), balance every part by measured loudness, add a hall."""
import numpy as np,mido,subprocess,hashlib,os,re,soundfile as sf
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=48000; SF2=os.environ.get('SF2','/usr/share/sounds/sf2/FluidR3_GM.sf2'); TMP=os.environ.get('BAND_TMP','audio/.band'); os.makedirs(TMP,exist_ok=True)
# name: (program, pan -1..1, level LUFS, hall send, timing slack in s) ; program 'd' = drum kit
INS={'pizz':(45,-.15,-22,.30,.006),'bass':(45,.12,-24,.22,.006),'str':(48,-.18,-24,.42,.01),'strlo':(48,.22,-25,.42,.01),'slow':(49,-.05,-26,.5,.012),'trem':(44,-.1,-27,.45,.004),'violin':(40,-.22,-22,.5,.01),'cello':(42,.2,-22,.48,.01),'contra':(43,.2,-25,.4,.008),
'flute':(73,-.12,-22,.42,.008),'picc':(72,-.1,-25,.42,.006),'clar':(71,.1,-22,.36,.008),'bsn':(70,.2,-21,.32,.007),'oboe':(68,.05,-23,.4,.008),'eh':(69,.08,-23,.42,.008),'whis':(78,0,-25,.45,.006),'ocar':(79,-.05,-23,.4,.007),'rec':(74,-.05,-24,.3,.004),
'horn':(60,-.24,-23,.55,.01),'tpt':(56,.22,-23,.42,.007),'tbn':(57,.3,-23,.42,.008),'tuba':(58,.18,-24,.36,.008),'mute':(59,.24,-23,.34,.007),'brass':(61,.1,-23,.45,.007),'choir':(52,0,-25,.6,.012),'ooh':(53,0,-26,.6,.012),
'piano':(0,0,-21,.34,.005),'cel':(8,.16,-23,.42,.004),'glock':(9,.22,-26,.42,.004),'mbox':(10,.02,-22,.36,.003),'vib':(11,-.1,-24,.42,.005),'mar':(12,.12,-23,.3,.005),'xyl':(13,.2,-25,.3,.004),'tub':(14,-.2,-26,.5,.004),'harp':(46,-.3,-24,.42,.005),'timp':(47,.05,-24,.42,.004),'hpsi':(6,-.1,-24,.34,.005),'gtr':(24,-.15,-24,.3,.006),
'reed':(20,-.08,-24,.22,.003),'calli':(82,.05,-27,.22,.003),'accord':(21,.06,-22,.3,.005),'churchorg':(19,0,-26,.5,.003),
'drum':('d',.05,-28,.24,.004),'orch':('o',0,-25,.45,.004)}
# slow-speaking instruments start a little early so that they land on the beat
LEAD=dict(cello=.10,contra=.09,slow=.09,choir=.08,strlo=.07,violin=.04,str=.03,horn=.03,pizz=.03,bass=.035,trem=.03,oboe=.03,eh=.02,tuba=.03,tbn=.02,reed=.012,accord=.018,picc=.03,clar=.022,flute=.018,rec=.018,brass=.03,ooh=.06)
NM={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nn(s):
    if isinstance(s,int): return s
    m=re.match(r'([A-G])([#b]*)(-?\d)$',s); return NM[m[1]]+m[2].count('#')-m[2].count('b')+12*(int(m[3])+1)
QUAL={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'maj7':(0,4,7,11),'dim':(0,3,6,9),'sus4':(0,5,7),'7sus4':(0,5,7,10),'add9':(0,2,4,7),'m6':(0,3,7,9),'6':(0,4,7,9),'m9':(0,3,7,10,2),'5':(0,7),'aug':(0,4,8),'hdim':(0,3,6,10),'9':(0,4,7,10,2),'sus2':(0,2,7)}
def ch(name):
    a,_,b=name.partition('/'); m=re.match(r'([A-G][#b]?)(.*)$',a); r=(NM[m[1][0]]+m[1].count('#')-m[1].count('b'))%12
    bs=r if not b else (NM[b[0]]+b.count('#')-b.count('b'))%12; return r,[(r+q)%12 for q in QUAL[m[2]]],bs
def voice(pcs,lo,hi,prev=None,n=None):
    """closed voicing between lo and hi that moves as little as possible from the previous one"""
    import itertools
    n=n or len(pcs); best=None; c=[p for p in range(lo,hi+1) if p%12 in pcs]
    for combo in itertools.combinations(c,min(n,len(c))):
        if len({p%12 for p in combo})<min(n,len(pcs)): continue
        sp=combo[-1]-combo[0]
        if sp>16: continue
        if any(b-a<2 for a,b in zip(combo,combo[1:])): continue
        s=sp*.15+(sum(min(abs(p-q) for q in prev) for p in combo)+sum(min(abs(p-q) for p in combo) for q in prev) if prev else abs(np.mean(combo)-(lo+hi)/2)*1.2)
        if best is None or s<best[0]: best=(s,combo)
    return list(best[1]) if best else voice(pcs[1:],lo,hi,prev,n-1) if len(pcs)>3 else c[:n]
def kw(x):
    b1,a1=[1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585]; b2,a2=[1,-2,1],[1,-1.99004745483398,.99007225036621]
    return lfilter(b2,a2,lfilter(b1,a1,x,axis=0),axis=0)
def lufs(x,gate=True):
    x=x if x.ndim==2 else np.stack([x,x],1); y=kw(x); n=int(.4*SR); h=n//4
    if len(y)<n: y=np.pad(y,((0,n-len(y)),(0,0)))
    cs=np.concatenate([[0],np.cumsum((y**2).sum(1))]); i=np.arange(0,len(y)-n+1,h); p=(cs[i+n]-cs[i])/n; p=p[p>10**((-70+.691)/10)]
    if not len(p): return -99
    if gate:
        g=np.mean(p)*.1; p=p[p>g]
    return -.691+10*np.log10(np.mean(p))
class Cue:
    def __init__(s,name,at,bpm=100,swing=.5,lv=0,hall=1,fi=.004,fo=.5,end=None,duck=1,room='hall'):
        s.name,s.at,s.swing,s.lv,s.hall,s.fi,s.fo,s.end,s.duck,s.room=name,at,swing,lv,hall,fi,fo,end,duck,room; s.map=[(0.,0.,60/bpm)]; s.ev={}; s.cc={}; s.level={}; s.post=[]; s.gain=[]; s.prev={}; s.slack=1; s.alias={}; s.extra=[]
    def tempo(s,b,bpm): t=s.t(b,0); s.map.append((b,t,60/bpm)); return s
    def rit(s,b0,b1,f,n=12):  # slow to f x the tempo between two beats
        q0=[m for m in s.map if m[0]<=b0+1e-9][-1][2]
        for i in range(n):
            u=(i+.5)/n; s.tempo(b0+(b1-b0)*i/n,60/(q0*(1+(1/f-1)*u)))
        return s
    def t(s,b,sw=1):
        if sw and s.swing!=.5:
            i=np.floor(b); f=b-i; b=i+(f*2*s.swing if f<=.5 else s.swing+(f-.5)*2*(1-s.swing))
        m=[m for m in s.map if m[0]<=b+1e-9]; m=m[-1] if m else s.map[0]; return m[1]+(b-m[0])*m[2]
    def b(s,t):
        m=[m for m in s.map if m[1]<=t+1e-9]; m=m[-1] if m else s.map[0]; return m[0]+(t-m[1])/m[2]
    def ns(s,p,t,d,n,v=80):
        for q in (n if isinstance(n,(list,tuple)) else [n]): s.ev.setdefault(p,[]).append((float(t),float(max(.03,d)),nn(q),int(np.clip(v,8,127))))
        return s
    def n(s,p,b,d,n,v=80): return s.ns(p,s.t(b),s.t(b+d)-s.t(b),n,v)
    def seq(s,p,b,text,v=80,tr=0,leg=.94,ends=False):
        """'A4:2 C5 | F5:.5. -:1' : pitch:beats, '.' short, '>' accent, '~' overlap, '-' rest, + stacks notes"""
        d=1
        for k in text.split():
            if k=='|': continue
            m=re.match(r'([^:.>~!]+)(?::([\d.]*\d))?([.>~!]*)$',k); d=float(m[2]) if m[2] else d; f=m[3]
            if m[1]!='-':
                ln=d*(min(.45,.5) if '.' in f else 1.06 if '~' in f else leg); s.n(p,b,ln,[nn(q)+tr for q in m[1].split('+')],v*(1.2 if '>' in f else .82 if '!' in f else 1))
            b+=d
        return b
    def pad(s,p,b,chords,beats=4,lo=52,hi=72,v=64,n=None,leg=1.01):
        for c in chords.split() if isinstance(chords,str) else chords:
            c,_,d=c.partition(':'); d=float(d) if d else beats
            if c!='-': r,pc,bs=ch(c); vo=voice(pc,lo,hi,s.prev.get(p),n); s.prev[p]=vo; s.n(p,b,d*leg,vo,v)
            b+=d
        return b
    def stab(s,p,b,c,d=.4,lo=52,hi=70,v=80,n=None): r,pc,bs=ch(c); vo=voice(pc,lo,hi,s.prev.get(p),n); s.prev[p]=vo; s.n(p,b,d,vo,v)
    def waltz(s,b,chords,bp='bass',cp='pizz',lo=53,hi=69,v=74,oct=2,n=3,dr=None,leg=.42):
        for i,c in enumerate(chords.split()):
            if c!='-':
                r,pc,bs=ch(c); lowr=12*(oct+1)+bs; lowr-=12 if lowr>12*(oct+1)+9 else 0; f=lowr+7 if (i%2 and '/' not in c and lowr+7<12*(oct+1)+12) else lowr
                if i%2 and '/' not in c and f==lowr: f=lowr-5
                if bp: s.n(bp,b,.8,f,v)
                if cp: vo=voice(pc,lo,hi,s.prev.get(cp),n); s.prev[cp]=vo; s.n(cp,b+1,leg,vo,v*.8); s.n(cp,b+2,leg,vo,v*.72)
                if dr: dr(b)
            b+=3
        return b
    def oom(s,b,chords,beats=2,bp='bass',cp='pizz',lo=53,hi=69,v=74,oct=2,n=3,leg=.4,off=1.):
        for i,c in enumerate(chords.split()):
            if c!='-':
                r,pc,bs=ch(c); lowr=12*(oct+1)+bs; lowr-=12 if lowr>12*(oct+1)+9 else 0; f=lowr if i%2==0 or '/' in c else lowr-5
                if bp: s.n(bp,b,.7,f,v)
                if cp:
                    vo=voice(pc,lo,hi,s.prev.get(cp),n); s.prev[cp]=vo; s.n(cp,b+off,leg,vo,v*.78)
                    if beats>=4: s.n(bp,b+2,.7,lowr-5 if f==lowr else lowr,v*.92) if bp else 0; s.n(cp,b+2+off,leg,vo,v*.74)
            b+=beats
        return b
    def arp(s,p,b,chords,pat='0 2 4 5 4 2',step=.5,base=41,v=60,leg=1.6,beats=None):
        """rolls chord tones upward from the lowest tone at or above base"""
        pat=[int(q) for q in pat.split()]
        for c in chords.split():
            if c!='-':
                r,pc,bs=ch(c); lad=[base+((bs-base)%12)]; q=lad[0]+1
                while len(lad)<12:
                    if q%12 in pc: lad.append(q)
                    q+=1
                for i,k in enumerate(pat): s.n(p,b+i*step,step*min(leg,max(.95,len(pat)-i-.05)),lad[k],v*(1 if i==0 else .84+.08*(i%2)))
            b+=len(pat)*step if beats is None else beats
        return b
    def gliss(s,p,t0,t1,a,b,scale=(0,2,4,5,7,9,11),v=60,v1=None):
        a,b=nn(a),nn(b); up=b>a; k=[q for q in range(min(a,b),max(a,b)+1) if q%12 in [x%12 for x in scale]]; k=k if up else k[::-1]
        for i,q in enumerate(k): u=i/max(1,len(k)-1); s.ns(p,t0+(t1-t0)*u**.92,.35,q,v+((v1 or v)-v)*u)
    def swell(s,p,*pts):  # expression curve [(time, 0..127)]
        s.cc.setdefault(p,[]).extend(pts); return s
    def add(s,t,x,send=.4): s.extra.append((t,x if x.ndim==2 else np.stack([x,x],1)*.707,send)); return s
    def slowdown(s,t0,t1,parts=None,end=.12):
        """like pulling the plug: from t0 the playback speed falls, silent at t1"""
        def f(x):
            n=len(x); t=np.arange(n)/SR-.5; u=np.clip((t-t0)/(t1-t0),0,1); rate=1-(1-end)*u**1.5; pos=np.cumsum(rate)/SR; pos=pos-pos[0]; g=np.where(t<t0,1,np.clip(1-((t-t0)/(t1-t0))**3,0,1))
            return np.stack([np.interp(pos*SR,np.arange(n),x[:,c])*g for c in range(2)],1)
        for p in parts or list(s.ev): s.post.append((p,f))
        return s
    def play(s,rng):
        """returns the dry sum and the hall send, both starting 0.5 s before the cue"""
        from concurrent.futures import ThreadPoolExecutor
        def one(p):
            q,pan,lvl,snd,sl=INS[s.alias.get(p,p).split('.')[0]]; r=np.random.default_rng(int(hashlib.md5((s.name+p).encode()).hexdigest()[:8],16)); mf=mido.MidiFile(ticks_per_beat=960); tr=mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=1000000))
            dch=q in('d','o'); c=9 if dch else 0; ev=[(0,0,mido.Message('control_change',channel=c,control=91,value=0)),(0,0,mido.Message('control_change',channel=c,control=93,value=0)),(0,1,mido.Message('program_change',channel=c,program={'d':0,'o':48}.get(q,q)))]
            pts=sorted(s.cc.get(p,[]))
            if pts:
                T=np.arange(pts[0][0],pts[-1][0]+.01,.03); V=np.interp(T,[a for a,_ in pts],[v for _,v in pts])
                ev.append((0,1,mido.Message('control_change',channel=c,control=11,value=int(np.clip(pts[0][1],0,127))))); ev+=[(a+.5,2,mido.Message('control_change',channel=c,control=11,value=int(np.clip(v,0,127)))) for a,v in zip(T,V)]
            cl={}
            for t,d,n,v in sorted(s.ev[p]):
                j=float(np.clip(r.normal(0,sl*s.slack),-.014,.014)); t0=max(0,t+.5+j-LEAD.get(s.alias.get(p,p).split('.')[0],0)); t1=max(t0+.025,t+.5+d); v=int(np.clip(v+r.normal(0,2.5),8,127))
                if n in cl and cl[n][0]>t0-.004: cl[n][1][0]=max(.0,t0-.006)
                off=[t1]; cl[n]=(t1,off); ev.append((t0,4,mido.Message('note_on',channel=c,note=n,velocity=v))); ev.append((off,3,mido.Message('note_off',channel=c,note=n,velocity=40)))
            ev=[(e[0][0] if isinstance(e[0],list) else e[0],e[1],e[2]) for e in ev]; ev.sort(key=lambda e:(e[0],e[1])); last=0
            for t,_,m in ev: k=round(t*960); tr.append(m.copy(time=k-last)); last=k
            tr.append(mido.MetaMessage('end_of_track',time=int(2.6*960))); h=hashlib.md5(repr([(str(m)) for m in tr]).encode()).hexdigest()[:16]; w=f'{TMP}/{h}.wav'
            if not os.path.exists(w):
                mf.save(f'{TMP}/{h}.mid'); subprocess.run(['fluidsynth','-ni','-g','.5','-R','0','-C','0','-r',str(SR),'-T','wav','-O','float','-o','synth.dynamic-sample-loading=1','-F',w+'.tmp',SF2,f'{TMP}/{h}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); os.replace(w+'.tmp',w)
            x,_=sf.read(w,dtype='float64',always_2d=True); x=x if x.shape[1]==2 else np.repeat(x,2,1); L=lufs(x); g=10**((s.level.get(p,lvl+{'c':-6,'h':-4,'x':-9}.get(p.split('.')[1] if '.' in p else '',0))-L)/20) if L>-70 else 0
            a=(pan+1)*np.pi/4; x=x*g*np.array([np.cos(a),np.sin(a)])*2**.5; return p,x,snd
        with ThreadPoolExecutor(2) as ex: R=list(ex.map(one,s.ev))
        n=max([len(x) for _,x,_ in R]+[int((t+.5)*SR)+len(x) for t,x,_ in s.extra])+int(3*SR); dry=np.zeros((n,2)); wet=np.zeros((n,2)); s.info={}
        for p,x,snd in R:
            for f in s.post:
                if f[0]==p: x=f[1](x)
            dry[:len(x)]+=x; wet[:len(x)]+=x*snd*s.hall; s.info[p]=round(lufs(x),1)
        for t,x,snd in s.extra: i=int((t+.5)*SR); dry[i:i+len(x)]+=x; wet[i:i+len(x)]+=x*snd*s.hall
        return dry,wet
def ir(rt=1.9,d=2.6,seed=3,pre=.02,dark=5200):
    r=np.random.default_rng(seed); n=int(d*SR); t=np.arange(n)/SR; out=np.zeros((n+int(pre*SR),2))
    for c in range(2):
        x=r.normal(0,1,n); y=np.zeros(n)
        for lo,hi,k in ((90,400,1.05),(400,1600,1.),(1600,dark,.72),(dark,11000,.42)): y+=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)*np.exp(-6.9*t/(rt*k))*{90:.8,400:1,1600:.8}.get(lo,.4)
        y*=np.minimum(1,t/.012+.15)
        for i in range(9): j=int((.007+.052*r.random())*SR); y[j]+=r.choice([-1,1])*(2.2-.18*i)
        out[int(pre*SR):,c]=y
    return out/np.sqrt((out**2).sum(0).mean())

def rcym(d=2.0,v=.25,seed=1):
    """suspended cymbal swell"""
    r=np.random.default_rng(seed); n=int((d+.9)*SR); t=np.arange(n)/SR; o=[]
    for c in range(2):
        x=sosfilt(butter(2,[2600,15000],'band',fs=SR,output='sos'),r.normal(0,1,n)); x+=.5*sosfilt(butter(2,[700,2600],'band',fs=SR,output='sos'),r.normal(0,1,n))
        x*=1+.35*sosfilt(butter(1,14,'low',fs=SR,output='sos'),r.normal(0,1,n))*18; o.append(x*np.where(t<d,(t/d)**2.6,np.exp(-(t-d)*3.2)))
    x=np.stack(o,1); return x/np.abs(x).max()*v
def theremin(pts,v=.12,vib=.35):
    """a wobbling glide through (time, note, level) points"""
    T=np.arange(0,pts[-1][0]+.4,1/SR); a=[p[0] for p in pts]; f=np.interp(T,a,[nn(p[1]) for p in pts]); k=int(.09*SR); f=np.convolve(np.pad(f,(k,k),'edge'),np.hanning(2*k+1)/np.hanning(2*k+1).sum(),'valid'); f=f[:len(T)]
    f=f+vib*np.sin(2*np.pi*5.6*T)*np.minimum(1,T/.5); ph=2*np.pi*np.cumsum(440*2**((f-69)/12))/SR; g=np.interp(T,a+[pts[-1][0]+.35],[p[2] for p in pts]+[0]); g=sosfilt(butter(1,9,'low',fs=SR,output='sos'),g)
    x=np.sin(ph)+.22*np.sin(2*ph)+.07*np.sin(3*ph); return x*g*v
