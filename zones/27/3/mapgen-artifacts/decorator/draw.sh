set -e
a(){ ./mgpy svgq.py add "$1" "$2"; }
st(){ for x in $3; do a $1 "<path id=\"stair-$2-$x\" class=\"rm-s-stair\" data-layer=\"stairs\" d=\"M$x,1011 L$x,1037\"/>"; done; }
st west-well w "480 484 489 493"
st east-well e "1555 1559 1564 1568"
a west-slab-chamber '<path id="slab-west" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M590,1014 L599,1014 L601,1019 L601,1029 L599,1034 L590,1034 Z"/>'
a west-slab-chamber '<path id="slab-west-lid" data-layer="landmarks" class="rm-s-decoration" d="M593,1021 L598,1021 L598,1027 L593,1027 Z"/>'
a east-slab-chamber '<path id="slab-east" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1459,1014 L1450,1014 L1447,1019 L1447,1029 L1450,1034 L1459,1034 Z"/>'
a east-slab-chamber '<path id="slab-east-lid" data-layer="landmarks" class="rm-s-decoration" d="M1450,1019 L1454,1019 L1454,1029 L1450,1029 Z"/>'
