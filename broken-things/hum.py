"""Otto's humming: the spectrum of his own 'mmm', moved along the tune with slides, a slow old-man vibrato, breaths and a new push on every note."""
import numpy as np,pyworld as pw,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from voice import say,SR as VR
OTTO="am_santa*.8+bm_george*.2"
A=[(0,2,69),(2,1,72),(3,2,77),(5,1,72),(6,2,74),(8,1,70),(9,3,69),(12,1,67),(13,1,69),(14,1,70),(15,2,74),(17,1,72),(18,1,72),(19,1,74),(20,1,76)]
B=[(21,3,77),(24,2,77),(26,1,74),(27,2,76),(29,1,72),(30,1.6,74)]
_e=None
def env():
    global _e
    if _e is None:
        a,_=say('Mmm.',OTTO,.7,.91,'','mːːːːːːm'); a=a.astype(np.float64); f,t=pw.harvest(a,VR,60,400); sp=pw.cheaptrick(a,f,t,VR); ap=pw.d4c(a,f,t,VR); p=np.log(sp).mean(1); v=f>0; i=np.where(v)[0]; c=i[len(i)//5:len(i)*3//5]; L=np.log(sp[c]).mean(0); fr=np.linspace(0,VR/2,len(L))
        # nasal balance of a real recorded 'mmm' (dB per band against the lowest band)
        lo=(60,200,400,700,1200,2000,3200,5000,8000); want=(0,1,-19,-28,-25,-30,-38,-44); mid=[(x*y)**.5 for x,y in zip(lo,lo[1:])]; e=[np.log(np.exp(L[(fr>=x)&(fr<y)]).mean()*(y-x)) for x,y in zip(lo,lo[1:])]
        L=L+np.interp(np.log(fr+30),np.log(mid),[(w-want[0])*np.log(10)/10-(q-e[0]) for w,q in zip(want,e)]); L0=np.log(sp[c]).mean(0); _e=(L,np.clip(ap[c].mean(0)+.12*np.clip((fr-900)/2500,0,1),0,1),np.log(sp[c])-L0,ap[c]-ap[c].mean(0))
    return _e
def hum(notes,beat,tr=-24,seed=1,vib=.2,tail=.5,air=.4,dip=.6,glide=.11,bright=-2.,drift=.09,scoop=.9,real=1.,det=.1):
    """notes: (beat, beats, midi); returns 24 kHz mono"""
    L,ap,dL,dA=env(); r=np.random.default_rng(seed); fp=.005; T=(notes[-1][0]+notes[-1][1])*beat+tail+.3; n=int(T/fp); t=np.arange(n)*fp; m=np.zeros(n); g=np.zeros(n); fr=np.linspace(0,VR/2,len(L)); br=[]
    lead=.12
    for i,(b,d,p) in enumerate(notes):
        a,z=b*beat+lead,(b+d)*beat+lead; k=(t>=a-.05)&(t<z+.4); dt=r.normal(0,det); m[k]=p+tr+dt; q=(t>=a-.05)&(t<a+.35); m[q]-=scoop*r.uniform(.5,1.2)*np.exp(-np.maximum(0,t[q]-a+.05)/.07)*(1 if i==0 or notes[i-1][2]<=p else .35); end=i==len(notes)-1 or notes[i+1][0]>b+d+.01; q=(t>=a-.03)&(t<z); u=(t[q]-a)/(z-a)
        push=.86+.14*np.exp(-np.maximum(0,u)*2.2); at=np.clip((t[q]-(a-.03))/.07,0,1)**.7; de=np.clip((z-t[q])/(.16 if (end or b+d in(12,)) else .035),0,1)**.6; g[q]=np.maximum(g[q],push*(1-dip*1.12+dip*1.12*at)*(1-dip+dip*de if not(end or b+d in(12,)) else de)*(1+.06*(p-72)/5))
        if b+d==12: br.append(z-.01)
    m[:np.argmax(m>0)]=m[m>0][0]; last=0
    for i in range(n): m[i]=m[i] or last; last=m[i]
    w=np.hanning(int(glide/fp)); w/=w.sum(); m=np.convolve(np.pad(m,(len(w)//2,len(w)-1-len(w)//2),'edge'),w,'valid')
    jit=np.convolve(r.normal(0,1,n+3),np.ones(4)/4,'valid')[:n]*.045; slow=np.convolve(r.normal(0,1,n+80),np.hanning(80)/np.hanning(80).sum(),'valid')[:n]*3; dep=np.zeros(n)
    for b,d,p in notes: q=(t>=b*beat+lead)&(t<(b+d)*beat+lead); x=t[q]-(b*beat+lead); dep[q]=np.clip((x-.16)/.35,0,1)*(vib if d>1 else vib*.45)
    m=m+dep*np.sin(2*np.pi*(4.9*t+.12*np.cumsum(slow)*fp))+slow*drift+jit
    f0=440*2**((m-69)/12); f0[g<.02]=0; SP=np.zeros((n,len(L)))
    tilt=np.clip(fr/3500,0,1)
    nf=len(dL); pos=np.cumsum(r.choice([-1,1,1,1,-1,1],n)); fi=np.abs((pos+nf)%(2*nf-2)-(nf-1)); AP=np.repeat(ap[None],n,0)+real*dA[fi]
    for i in range(n): SP[i]=np.exp(L+real*dL[fi[i]]+bright*tilt+(g[i]-.8)*2.2*tilt+.18*slow[i]*np.sin(fr/900+slow[i]))*g[i]**2*(1+.10*jit[i]/.045)
    y=pw.synthesize(f0,np.maximum(SP,1e-16),np.clip(AP+.03*tilt+air*np.clip((fr-500)/1500,0,1),0,1),VR,fp*1000)
    for z in br:   # a small breath through the nose
        k=int(.2*VR); x=sosfilt(butter(2,[900,4200],'band',fs=VR,output='sos'),r.normal(0,1,k))*np.hanning(k)**1.3; i=int(z*VR); y[i:i+k]+=x[:max(0,len(y)-i)]*np.abs(y).max()*.035
    return y/np.sqrt(np.mean(y[np.abs(y)>.05*np.abs(y).max()]**2))*.11
if __name__=='__main__':
    from ears import tagger,f0
    tg=tagger(2,6)
    for tr in (-24,-12):
        for v in (.28,):
            y=hum(A,.438,tr,vib=v); sf.write(f'audio/.vox/hum_{-tr}.wav',y,VR); print(tr,round(len(y)/VR,2),'peak',round(abs(y).max(),2),tg(y.astype(np.float32),VR))
            f,_=pw.harvest(y,VR,60,500); f=f[:]; got=[]
            for b,d,p in A: a=int((b*.438+.12+.12)/.005); z=int(((b+d)*.438+.08)/.005); q=f[a:z]; q=q[q>0]; got.append(round(69+12*np.log2(np.median(q)/440)-p-tr,2) if len(q) else None)
            print('   pitch error in semitones per note:',got)
