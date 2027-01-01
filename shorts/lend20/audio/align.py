import json,re,subprocess
from pocketsphinx import Decoder
T='''Never lend your homeboy twenty dollars. He says, "I got you Friday, bro." He did NOT say which damn Friday. So Friday comes. You text him, "Yo, you got that twenty?" He leaves you on read. Then he posts a picture... on a JET SKI. You say, "Nice jet ski." He says, "Bro, I'm struggling." So you pull up to his house. He's got a gold door. A gold dog. And a butler. The butler says, "He's not home." You can SEE him. He's standing right there! He's pretending to be a lamp! So you take his ass to court. The judge says, "How much?" You say, "Twenty dollars." The judge leans in and says, "He owes ME fifty." Sixty years go by. You're old as hell. And he finally dies. The lawyer reads the will. "To my best friend, I leave... the twenty dollars." You start crying. You open the envelope. It's fifteen. Then the coffin opens. He sits up and says, "I got you Friday, bro."'''
ws=T.split(); cl=[re.sub(r"[^a-z']",'',w.lower()) for w in ws]
pcm=subprocess.run('ffmpeg -v error -i v.wav -ac 1 -ar 16000 -f s16le -'.split(),capture_output=True).stdout
d=Decoder(samprate=16000,loglevel='FATAL')
for w in set(cl):
    if d.lookup_word(w) is None: print('OOV',w); d.add_word(w,{'homeboy':'HH OW M B OY','ski':'S K IY'}.get(w,'AH'),True)
d.set_align_text(' '.join(cl)); d.start_utt(); d.process_raw(pcm,full_utt=True); d.end_utt()
S=[(s.start_frame/100,(s.end_frame+1)/100,re.sub(r'\(\d\)','',s.word)) for s in d.seg() if not s.word.startswith(('<','['))]
assert [s[2] for s in S]==cl,(len(S),len(cl))
json.dump([[a,b,w] for (a,b,_),w in zip(S,ws)],open('w.json','w'))
print(len(ws),' '.join(f'{a:.2f}:{w}' for (a,b,_),w in zip(S,ws)))
