#!/bin/bash
# crop.sh X0,Y0 X1,Y1 maps [zoom]
xi crop 234 0 $1 $2 --zoom ${4:-2} --maps $3 --ruler ${@:5} | grep png
