#!/bin/bash
# run.sh SHORT still|anim OUT WIDTH SPP [shots...] : 4 parallel single-thread Blender workers
cd "$(dirname "$0")/.."; N=$1 M=$2 O=$3 W=$4 S=$5; shift 5
L=${@:-$(grep -oP '^def \Ks\d\d(?=\()' shorts/$N/shots.py)}
echo $L | tr ' ' '\n' | TH=1 xargs -P4 -n1 python3 shorts/$N/shots.py $M $O $W $S 2>&1 | grep -a "##\|Error\|, line" | grep -v CUEW
