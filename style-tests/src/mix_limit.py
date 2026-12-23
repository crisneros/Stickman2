"""The look-ahead limiter from the film's mix (mix.py runs the whole film when imported, so it lives here on its own)."""
import numpy as np
from scipy.signal import resample_poly
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000
def limit(x,c):
    a=int(.004*SR); up=np.abs(resample_poly(x,2,1,axis=0)).max(1)[:2*len(x)].reshape(-1,2).max(1); pk=np.maximum(np.abs(x).max(1),up); g=np.minimum(1,c/(maximum_filter1d(pk,2*a+1)+1e-9)); r=np.exp(-1/(.09*SR)); b=48; m=len(g)//b*b; G=g[:m].reshape(-1,b).min(1); o=np.empty_like(G); s=1.; rb=r**b
    for i,v in enumerate(G): s=min(v,1-(1-s)*rb); o[i]=s
    o=np.minimum(o,np.minimum(np.append(o[1:],1),np.insert(o[:-1],0,1))); y=np.interp(np.arange(len(g)),np.arange(len(o))*b+b/2,o); return x*np.minimum(uniform_filter1d(y,a),1)[:,None]
