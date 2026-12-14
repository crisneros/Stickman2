import json, sys, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
M='/tmp/claude-0/s/787383741317/scratchpad/models/'
k=Kokoro(M+'kokoro-v1.0.onnx', M+'voices-v1.0.bin')
lines=json.load(open('/home/user/Stickman2/lullaby/lines.json'))
voice=sys.argv[1] if len(sys.argv)>1 else 'af_heart'
for i,l in enumerate(lines):
    a,sr=k.create(l['tts'], voice=voice, speed=l.get('speed',0.95), lang='en-us')
    # trim silence
    th=0.01; idx=np.where(np.abs(a)>th)[0]; a=a[max(idx[0]-int(.03*sr),0):idx[-1]+int(.06*sr)]
    sf.write(f'/home/user/Stickman2/lullaby/audio/l{i:02d}.wav', a, sr)
    print(i, round(len(a)/sr,2), l['tts'])
