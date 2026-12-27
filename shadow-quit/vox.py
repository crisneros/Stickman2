"""The little noises people make, spoken by the same voices as the film: KOKORO_DIR=... python3 vox.py  -> audio/.vox/*.wav"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(1,os.path.join(HERE,'..','broken-things')); os.chdir(HERE)
import numpy as np,soundfile as sf
from script import V
from voice import say,SR
os.makedirs('audio/.vox',exist_ok=True)
L={'oof':('G','Oof!',1.0),'ow_s':('S','Ow!',1.0),'ow_m':('M','Ow!',1.0),'huh':('G','Huh?',1.0),'teehee':('C','Hee hee hee!',1.15),'aah_d':('D','Aah!',.9)}
for n,(who,text,k) in L.items():
    mix,sp,pit,fx=V[who]; a,_=say(text,mix,sp*k,pit,fx); a=np.asarray(a); e=np.abs(a); on=np.flatnonzero(e>e.max()*.04); a=a[max(0,on[0]-200):on[-1]+800]; sf.write(f'audio/.vox/{n}.wav',a/np.abs(a).max()*.9,SR); print(n,round(len(a)/SR,2),'s')
