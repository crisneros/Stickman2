"""Fetches the free fonts (SIL Open Font License) used by the style tests and turns them into .ttf files.   python3 src/get_fonts.py fonts   (needs npm, pip install fonttools brotli)"""
import subprocess,sys,os
from fontTools.ttLib import TTFont
NEED={'chango':['400-normal'],'titan-one':['400-normal'],'limelight':['400-normal'],'im-fell-english':['400-normal','400-italic'],'fredoka':['700-normal']}
out=os.path.abspath(sys.argv[1]); os.makedirs(out,exist_ok=True); subprocess.run(['npm','install','--silent','--no-audit','--no-fund','--prefix',out,*('@fontsource/'+n for n in NEED)],check=True)
for n,st in NEED.items():
    for s in st: f=TTFont(f'{out}/node_modules/@fontsource/{n}/files/{n}-latin-{s}.woff2'); f.flavor=None; f.save(f'{out}/{n}-{s}.ttf'); print(f'{n}-{s}.ttf')
