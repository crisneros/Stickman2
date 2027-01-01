import sys,glob
from PIL import Image
d,o,cols,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); f=sorted(glob.glob(d+'/*.jpg')) if len(sys.argv)<6 else sys.argv[5:]
n=len(f);h=w*16//9;s=Image.new('RGB',(cols*w,-(-n//cols)*h))
for i,p in enumerate(f): s.paste(Image.open(p).resize((w,h)),(i%cols*w,i//cols*h))
s.save(o,quality=90)
