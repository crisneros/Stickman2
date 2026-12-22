"""Listening tests: speech recognition (is each line understood?) and sound classification (what does it sound like?)."""
import sherpa_onnx,numpy as np,os,re,csv
Q=os.environ.get('EARS_DIR','models')
def _16(a,sr):
    from scipy.signal import resample_poly
    from math import gcd
    g=gcd(16000,sr); return resample_poly(a,16000//g,sr//g).astype(np.float32) if sr!=16000 else a.astype(np.float32)
def asr(th=1):
    d=Q+'/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
    r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',model_type='nemo_transducer',num_threads=th)
    def f(a,sr): a=_16(a,sr); s=r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(4800,np.float32),a,np.zeros(8000,np.float32)])); r.decode_stream(s); return s.result.text.strip()
    return f
def tagger(th=1,k=6):
    d=Q+'/tag/sherpa-onnx-ced-base-audio-tagging-2024-04-19/'
    c=sherpa_onnx.AudioTaggingConfig(model=sherpa_onnx.AudioTaggingModelConfig(ced=d+'model.int8.onnx',num_threads=th),labels=d+'class_labels_indices.csv',top_k=k); T=sherpa_onnx.AudioTagging(c)
    def f(a,sr): s=T.create_stream(); s.accept_waveform(16000,_16(a,sr)); return [(e.name,round(e.prob,2)) for e in T.compute(s)]
    return f
norm=lambda s: re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
def wer(a,b):
    a,b=norm(a),norm(b); d=np.arange(len(b)+1)
    for i in range(1,len(a)+1):
        p=d.copy(); d[0]=i
        for j in range(1,len(b)+1): d[j]=min(p[j]+1,d[j-1]+1,p[j-1]+(a[i-1]!=b[j-1]))
    return d[-1]/max(1,len(a))
def f0(a,sr):
    import pyworld; x=a.astype(np.float64); f,t=pyworld.harvest(x,sr,60,600); f=f[f>0]; return float(np.median(f)) if len(f) else 0
