#!/bin/bash
# finish.sh SHORT FRAMES OUT.mp4 [WIDTH] [CRF] : captions + vignette + grain, audio, srt
cd "$(dirname "$0")/.."; N=$1 F=$2 O=$3 W=${4:-1080} C=${5:-19}; T=$(mktemp -d); n=$(ls $F/*.jpg | wc -l)
python3 engine/captions.py shorts/$N/audio/w.json $F $T 24 $n $W
ffmpeg -v error -y -framerate 24 -i $T/%05d.jpg -i shorts/$N/audio/master.wav -vf hqdn3d=1:1:2:2 -c:v libx264 -preset medium -crf $C -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest $O
mkdir -p ${O%.mp4}_frames && mv $T/* ${O%.mp4}_frames/; rmdir $T
python3 - shorts/$N/audio/w.json ${O%.mp4}.srt <<'P'
import sys,json;sys.path.insert(0,'engine');from captions import chunks
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
open(sys.argv[2],'w').write('\n'.join(f'{i+1}\n{f(c[0][0])} --> {f(c[-1][1])}\n'+' '.join(x[2] for x in c)+'\n' for i,c in enumerate(chunks(json.load(open(sys.argv[1]))))))
P
ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of csv=p=0 $O
