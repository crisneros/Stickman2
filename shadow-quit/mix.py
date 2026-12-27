"""The finished soundtrack. Voice on top, the band ducked under it, effects in between, all through a kind old radio: no deep bass, a soft top, a little warmth, a little crackle.
When Norman finally dances the sound opens up. -16 LUFS, peaks under -1.5 dBTP.   python3 mix.py [voice music fx]"""
import numpy as np,soundfile as sf,json,sys,os,time
from multiprocessing import Pool
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
from scipy.ndimage import maximum_filter1d,uniform_filter1d
import sfx
sys.path.append('../broken-things'); from band import kw,ir
SR=48000; TL=json.load(open('src/timeline.json')); SC=TL['scenes']; LN=TL['lines']; N=int(TL['dur']*SR); CU=[(c+[0,0])[:5] for c in json.load(open('audio/cues.json'))]; AIR=sfx.AIR; T0_={s['name']:s['t0'] for s in SC}
scene=lambda t:[s for s in SC if s['t0']<=t+1e-6][-1]
SOFT={'crickets':-4,'nightair':-5,'sea':-3,'crowd':-3,'rain':-2,'camerarun':-3,'purr':1}
def loud(x,w=.3): p=np.pad(x,(0,max(0,int(w*SR)-len(x)))); k=kw(p); return -.691+10*np.log10(uniform_filter1d(k**2,int(w*SR),mode='constant').max()+1e-12)   # loudest 0.3 s, ear-weighted
JOBS=[]
def plan():
    cnt={}
    for j,(n,t,v,pan,q) in enumerate(CU):
        if v<=0 or n in sfx.SILENT: continue
        k=cnt[n]=cnt.get(n,-1)+1; nx=[c[1] for c in CU[j+1:] if c[0]==n]; e=scene(t)['t1']; d=(min(nx[0] if nx else 1e9,e)-t) if n in AIR else 5.; JOBS.append((n,t,v,pan,q,k,max(.4,d+(.4 if n in('wind','sea','nightair') else 0))))
plan()
def one(i):
    n,t,v,pan,q,k,d=JOBS[i]; sfx.base.R=np.random.default_rng(1000+i); x=sfx.make(n,k,q,d,scene(t)['name'])
    if x is None: return i,None
    x=np.asarray(x,dtype=np.float64); x=x-x.mean(); g=10**(((-18+SOFT.get(n,0) if n in AIR else -14)+20*np.log10(v)-loud(x))/20); x=x*g; p=np.abs(x).max(); cap=.62*v**.5; x=x*min(1,cap/p) if p>cap else x; return i,x.astype(np.float32)
def pancat(x,p): a=(p+1)*np.pi/4; return np.stack([x*np.cos(a),x*np.sin(a)],1)*2**.5
def curve(depth,at=.17,rel=.6,gap=.75,lead=.06):   # one smooth fader move per spoken passage, not per word
    L=sorted((l['t0'],l['t1']) for l in LN.values()); M=[list(L[0])]
    for a,b in L[1:]:
        if a-M[-1][1]<gap: M[-1][1]=max(b,M[-1][1])
        else: M.append([a,b])
    r=1000; t=np.arange(int(TL['dur']*r)+r)/r; g=np.zeros(len(t))
    for a,b in M: q=(t>a-lead-at)&(t<=b+rel+.1); u=np.minimum(np.clip((t[q]-(a-lead-at))/at,0,1),np.clip(1-(t[q]-b-.08)/rel,0,1)); g[q]=np.maximum(g[q],u*u*(3-2*u))
    return np.interp(np.arange(N)/SR,t,10**(-depth*g/20))[:,None],M
def tp(x): return max(np.abs(resample_poly(x[:,c],4,1)).max() for c in (0,1))
def lufs(x): k=np.stack([kw(x[:,c]) for c in (0,1)],1)**2; b=int(.4*SR); h=int(.1*SR); c=np.concatenate([[0],np.cumsum(k.sum(1))]); z=(c[b::h]-c[:-b:h][:len(c[b::h])])/b; l=-.691+10*np.log10(z+1e-12); q=z[l>-70]; r=-.691+10*np.log10(q.mean())-10; return -.691+10*np.log10(z[(l>-70)&(l>r)].mean())
def limit(x,c):
    a=int(.004*SR); pk=np.maximum(np.abs(x).max(1),np.abs(resample_poly(x,2,1,axis=0)).max(1).reshape(-1,2).max(1)); g=np.minimum(1,c/(maximum_filter1d(pk,2*a+1)+1e-9)); r=np.exp(-1/(.09*SR)); b=48; m=len(g)//b*b; G=g[:m].reshape(-1,b).min(1); o=np.empty_like(G); s=1.; rb=r**b
    for i,v in enumerate(G): s=min(v,1-(1-s)*rb); o[i]=s
    o=np.minimum(o,np.minimum(np.append(o[1:],1),np.insert(o[:-1],0,1))); y=np.interp(np.arange(len(g)),np.arange(len(o))*b+b/2,o); return x*np.minimum(uniform_filter1d(y,a),1)[:,None]
SB=butter(2,[500,5000],'band',fs=SR,output='sos')
def band10(x): return uniform_filter1d(sosfilt(SB,x)**2,SR//10)[::480]
def radio(x,lo,hi,drive,width=1.,mid=.18):   # the old radio
    y=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x,axis=0); y=sosfilt(butter(3,hi,'low',fs=SR,output='sos'),y,axis=0); y=y+mid*sosfilt(butter(1,[900,2600],'band',fs=SR,output='sos'),y,axis=0)
    if width<1: m=y.mean(1,keepdims=True); y=m+(y-m)*width
    s=.16; return np.tanh(y/s*.55*drive)/(.55*drive)*s
def crackle(n):
    r=np.random.default_rng(5); x=np.zeros(n); k=r.integers(0,n,int(n/SR*9)); x[k]+=r.normal(0,1,len(k))*r.random(len(k))**3; k=r.integers(0,n,int(n/SR*.5)); x[k]+=r.choice([-1,1],len(k))*(1.+1.4*r.random(len(k))); x=sosfilt(butter(1,[900,6000],'band',fs=SR,output='sos'),x)*.055; h=sosfilt(butter(1,[300,6000],'band',fs=SR,output='sos'),r.normal(0,1,n)); return x+h/h.std()*10**(-61/20)
def opens():   # 0: old radio, 1: you are in the room. It opens on the first big bar of the dance
    t=np.arange(N)/SR; a=T0_['dance']; b=a+40*60/184; return np.interp(t,[a-.6,a,b-.15,b],[0,.35,.35,1.])[:,None]
def voice():
    v,r=sf.read('audio/voice.wav'); v=resample_poly(v,SR,r)[:N]; v=np.pad(v,(0,N-len(v))); v=sosfilt(butter(2,95,'high',fs=SR,output='sos'),v); v=v+.18*sosfilt(butter(1,3600,'high',fs=SR,output='sos'),v); k=kw(v)**2; lv={}
    for n,l in LN.items(): p=uniform_filter1d(k[int(l['t0']*SR):int(l['t1']*SR)],SR//10)[::480]; lv[n]=10*np.log10(p[p>p.max()*.02].mean()+1e-12) if p.max()>1e-8 else None
    med=np.median([q for q in lv.values() if q is not None]); g=np.ones(N); room=ir(.45,.7,9,.006,4500); send=np.zeros(N)
    for n,l in LN.items():   # even out the lines, put the characters in the room, keep the storyteller close
        a,b=int((l['t0']-.02)*SR),int((l['t1']+.05)*SR); a=max(0,a); w=np.ones(b-a); m=480; w[:m]=np.linspace(0,1,m); w[-m:]=np.linspace(1,0,m)
        if lv[n] is not None: g[a:b]*=1+(10**(np.clip(.7*(med-lv[n]),-5,6)/20)-1)*w
        if l['who']!='N': send[a:b]=np.maximum(send[a:b],w)
    v=v*g; y=v[:,None]*np.ones(2)+np.stack([fftconvolve(v*send,room[:,c])[:N] for c in (0,1)],1)*.13; y=y*10**((-17-lufs(y))/20); y=radio(y,110,9000,.55,1.,.10); return y*10**((-17-lufs(y))/20)
def music():
    m,_=sf.read('audio/music.wav',dtype='float32'); m=np.pad(m[:N].astype(np.float64),((0,max(0,N-len(m))),(0,0))); o=opens(); L=lufs(m); a=radio(m,115,7600,.9,.45); b=radio(m,45,15000,.45,1.,.05); a*=10**((L-lufs(a))/20); b*=10**((L-lufs(b))/20); return a*(1-o)+b*o
def effects(w):
    fx=np.zeros((N,2)); sd=np.zeros((N,2))
    for i in range(w,len(JOBS),2):
        _,x=one(i)
        if x is None: print('no sound for',JOBS[i][0]); continue
        n,t,_,pan,_,_,_=JOBS[i]; a=max(0,int(t*SR)); y=pancat(x,pan)[:N-a]; e=int((scene(t)['t1']+.5)*SR)-a
        if n in AIR and e<len(y): y=y[:e].copy(); y[-min(e,SR//2):]*=np.linspace(1,0,min(e,SR//2))[:,None]
        fx[a:a+len(y)]+=y
        if n not in AIR: sd[a:a+len(y)]+=y
    hall=ir(.7,1.0,4,.01,5000); y=fx+np.stack([fftconvolve(sd[:,c],hall[:,c])[:N] for c in (0,1)],1)*.10; o=opens(); return radio(y,80,8000,.6,.6)*(1-o)+radio(y,45,14000,.4,1.,.05)*o
PARTS={'voice':voice,'music':music,'fx0':lambda:effects(0),'fx1':lambda:effects(1)}
def build(p): np.save(f'audio/.vox/{p}.npy',PARTS[p]().astype(np.float32)); return p
def ride(V,X,want,most):   # extra fader dips on single lines where something covers the words
    v,x=band10(V.mean(1)),band10(X.mean(1)); t=np.arange(N//480+1)*.01; g=np.zeros(len(t)); c=0
    for l in LN.values():
        a,b=int(l['t0']*100),int(l['t1']*100)
        if v[a:b].max()<1e-7: continue
        q=v[a:b]>np.percentile(v[a:b],90)*.03; d=want-10*np.log10(v[a:b][q].mean()/(x[a:b][q].mean()+1e-12))
        if d>.5: d=min(d,most); c+=1; u=np.minimum(np.clip((t-(l['t0']-.16))/.14,0,1),np.clip(1-(t-l['t1']-.02)/.22,0,1)); g=np.maximum(g,d*u)
    return 10**(-np.interp(np.arange(N)/SR,t,g)/20)[:,None],c
if __name__=='__main__':
    T0=time.time(); A=sys.argv[1:]; todo=[a for a in A if a in PARTS]+(['fx0','fx1'] if 'fx' in A else []) or [p for p in PARTS if '--all' in A or not os.path.exists(f'audio/.vox/{p}.npy')]
    with Pool(3) as P: P.map(build,todo,chunksize=1)
    G=lambda p:np.load(f'audio/.vox/{p}.npy').astype(np.float64); V=G('voice'); m=G('music'); fx=G('fx0')+G('fx1'); t1=time.time(); D9,M=curve(9.); m=m*D9*10**(-.3/20); fx=fx*curve(4.5,.1,.3,.35)[0]*10**(-1/20)
    g,c1=ride(V,m,12.,8); m*=g; g,c2=ride(V,fx,11.,12); fx*=g; z=crackle(N)[:,None]*np.ones(2)*(1-.75*opens()); st={'voice':V,'music':m,'sfx':fx}; x=V+m+fx+z
    for k in range(3): x=limit(x*10**((-16-lufs(x))/20),10**(-1.9/20))
    x[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]; print(f'{len(JOBS)} effects, {lufs(x):.2f} LUFS, {20*np.log10(tp(x)):.2f} dBTP, {len(M)} fader moves + {c1} music and {c2} effect dips, parts {t1-T0:.0f} s, mix {time.time()-t1:.0f} s'); sf.write('audio/mix.wav',x.astype(np.float32),SR,subtype='PCM_24')
    for n,y in st.items(): np.save(f'audio/.vox/stem_{n}.npy',y.astype(np.float32))
