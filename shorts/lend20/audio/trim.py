import numpy as np, soundfile as sf
x,sr=sf.read('vo.wav'); h=480
rms=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)])
q=rms<0.008
out=[];i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]: j+=1
    seg=x[i*h:j*h]
    if q[i]:
        n=j-i; keep=min(n, 17 if n<60 else 26)
        if i==0: keep=4
        a=keep*h//2; 
        if n>keep:
            s1=seg[:a].copy(); s2=seg[-a:].copy(); seg=np.r_[s1,s2]
    out.append(seg);i=j
y=np.concatenate(out);print(len(x)/sr,len(y)/sr);sf.write('vt.wav',y,sr)
