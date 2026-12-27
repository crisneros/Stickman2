"""Downloads the recorded sound effects from mixkit.co (free licence, https://mixkit.co/license/). The files stay out of the repo."""
import urllib.request,os,sys,re,concurrent.futures as cf
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); D='audio/mixkit'; os.makedirs(D,exist_ok=True)
IDS=eval(re.search(r'^IDS=(\[.*?\])',open('sfx.py').read(),re.M)[1])
def get(i):
    o=f'{D}/{i}.mp3'
    if os.path.exists(o) and os.path.getsize(o)>2000: return
    q=urllib.request.Request(f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}-preview.mp3',headers={'User-Agent':'Mozilla/5.0'}); d=urllib.request.urlopen(q,timeout=40).read(); open(o,'wb').write(d)
ids=[int(x) for x in sys.argv[1:]] or IDS
with cf.ThreadPoolExecutor(6) as ex:
    for i,f in [(i,ex.submit(get,i)) for i in ids]:
        try: f.result()
        except Exception as e: print(i,e)
print(len(ids),'sounds ready')
