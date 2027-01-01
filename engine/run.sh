#!/bin/bash
# run.sh still|anim OUT WIDTH SPP [shots...] : 4 parallel single-thread Blender workers
cd "$(dirname "$0")/.."; M=$1 O=$2 W=$3 S=$4; shift 4
L=${@:-$(python3 -c "print(*['s%02d'%i for i in range(1,30)])")}
echo $L | tr ' ' '\n' | TH=1 xargs -P4 -n1 python3 shorts/lend20/shots.py $M $O $W $S 2>&1 | grep -a "##\|Error\|line"
