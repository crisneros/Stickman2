"""Burned captions: white 1-3 word chunks, tilted, black sticker outline, current word orange. captions.py words.json frames_dir out_dir fps n W [--y .665]"""
import sys,json,re,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../shorts/lend20/fonts/ArchivoBlack.ttf')
SUB={'twenty':'$20','fifty':'$50','fifteen':'$15','sixty':'60'}
def chunks(w):
    out=[];c=[];i=0
    w=[list(x) for x in w]; m=[]
    for k,(a,b,t) in enumerate(w):  # "twenty dollars" -> $20
        k0=re.sub(r'[^a-z]','',t.lower())
        if k0=='dollars': m[-1][1]=b; m[-1][2]+=re.sub(r'[A-Za-z"]','',t); continue
        if k0 in SUB: t=re.sub(r'[A-Za-z]+',lambda _:SUB[k0],t)
        m.append([a,b,t.upper().replace('"','').replace('...','…')])
    for a,b,t in m:
        L=sum(len(x[2])+1 for x in c)+len(t)
        if c and (len(c)>=3 or L>13 or c[-1][2][-1] in '.,?!…' or a-c[-1][1]>.35): out.append(c);c=[]
        c.append([a,b,t])
    out.append(c); return [[[a,b,t.replace('…','...').rstrip(',')] for a,b,t in c] for c in out]
def render(c,act,W,sc=1):
    f=ImageFont.truetype(F,int(W*.084*sc)); sp=int(W*.022*sc); ws=[f.getlength(t) for _,_,t in c]; tot=sum(ws)+sp*(len(c)-1)
    if tot>W*.86: return render(c,act,W,sc*W*.85/tot)
    im=Image.new('RGBA',(W,int(W*.25)),(0,0,0,0)); d=ImageDraw.Draw(im); y=im.height//2
    for p in range(2):
        x=(W-tot)/2
        for i,((_,_,t),w) in enumerate(zip(c,ws)):
            if p==0:
                d.text((x+W*.004,y+W*.007),t,font=f,fill='#0c0c10',anchor='lm',stroke_width=int(W*.0155),stroke_fill='#0c0c10')
                d.text((x,y),t,font=f,fill='#0c0c10',anchor='lm',stroke_width=int(W*.0145),stroke_fill='#0c0c10')
            else: d.text((x,y),t,font=f,fill='#ff8a2b' if i==act and len(c)>1 else '#ffffff',anchor='lm')
            x+=w+sp
    return im.rotate(2.2,resample=Image.BICUBIC)
if __name__=='__main__':
    wj,src,out,fps,n,W=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); Hh=W*16//9
    C=chunks(json.load(open(wj))); os.makedirs(out,exist_ok=True); cache={}
    import numpy as np
    yy,xx=np.mgrid[0:Hh,0:W]; rr=np.hypot((xx-W/2)/(W*.5),(yy-Hh*.46)/(Hh*.5)); vig=(1-.34*np.clip((rr-.55)/.85,0,1)**1.5)[...,None].astype('f4')
    def one(i):
        im=Image.open(f'{src}/{i:05d}.jpg').convert('RGB').resize((W,Hh),Image.LANCZOS)
        a=np.asarray(im).astype('f4')*1.04*vig+np.random.default_rng(i).normal(0,2.0,(Hh,W,1)); im=Image.fromarray(np.clip(a,0,255).astype('u1'))
        T=i/fps+.02
        for k,c in enumerate(C):
            e=min(c[-1][1]+.35,C[k+1][0][0] if k+1<len(C) else 1e9)
            if c[0][0]<=T<e:
                act=max([j for j,x in enumerate(c) if x[0]<=T]); cap=render(c,act,W)
                q=T-c[0][0]; s=.72 if q<.03 else (1.09 if q<.075 else 1)
                if s!=1: cap=cap.resize((int(cap.width*s),int(cap.height*s)),Image.BICUBIC)
                im.paste(cap,((W-cap.width)//2,int(Hh*.665)-cap.height//2),cap); break
        im.save(f'{out}/{i:05d}.jpg',quality=96,subsampling=0)
    from multiprocessing import Pool
    with Pool(4) as p: p.map(one,range(n),chunksize=12)
