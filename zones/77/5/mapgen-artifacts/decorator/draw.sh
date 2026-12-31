set -e
flight(){ # area x0 x1 ystart
 for i in 0 1 2 3 4 5 6 7 8 9; do y=$(($4+5*i))
  ./mgpy svgq.py add $1 "<line id=\"$1-tread-$((i+1))\" data-layer=\"stairs\" class=\"rm-s-stair\" x1=\"$2\" y1=\"$y\" x2=\"$3\" y2=\"$y\"/>"; done; }
flight stairs-f-6 770 798 682; flight stairs-i-6 1090 1118 682
flight stairs-f-11 770 798 1321; flight stairs-i-11 1090 1118 1321
plat(){ ./mgpy svgq.py add $1 "<circle id=\"$1-platform\" data-layer=\"landmarks\" class=\"rm-s-detail\" cx=\"$2\" cy=\"$3\" r=\"16\"/>"
 ./mgpy svgq.py add $1 "<circle id=\"$1-column\" data-layer=\"landmarks\" class=\"rm-f-paper rm-s-building\" cx=\"$2\" cy=\"$3\" r=\"5\"/>"; }
plat chamber-f-7 784 864; plat chamber-j-7 1264 864; plat chamber-f-9 784 1184; plat chamber-j-9 1264 1184
