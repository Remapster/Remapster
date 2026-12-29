#!/bin/bash
# x0 y0 x1 y1 zoom maps ids -> scratch/s-x0-y0.png
./xi crop 218 0 $1,$2 $3,$4 --zoom $5 --maps ${6:-floorplan,texture:desert,walls:desert,height:desert} --ids ${7:-drawing} >/dev/null 2>&1
cp "$(ls -t views/sheet*-$1-$2-$3-$4-*.png | head -1)" scratch/s-$1-$2.png
