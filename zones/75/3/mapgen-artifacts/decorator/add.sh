set -e
add(){ ./mgpy svgq.py add "$1" "$2"; }
tele(){ g=$1 n=$2 x=$3 y=$4
add $g "<rect id=\"teleporter-$n.base\" data-layer=\"landmarks\" class=\"rm-f-paper rm-s-building\" x=\"$((x-10))\" y=\"$((y-10))\" width=\"20\" height=\"20\"/>"
add $g "<circle id=\"teleporter-$n.disc\" data-layer=\"landmarks\" class=\"rm-f-paper rm-s-building\" cx=\"$x\" cy=\"$y\" r=\"6\"/>"; }
tele north-west-chambers nw 896 896
tele north-east-chambers ne 1152 896
tele west-hall-chambers w 832 1152
tele east-hall-chambers e 1216 1152
tele south-west-chambers sw 960 1280
tele south-east-chambers se 1088 1280
pl(){ g=$1 n=$2 cx=$3 cy=$4 a=$5 b=$6 s=$7
p(){ echo "$((cx+a*$1)),$((cy+b*$2))"; }
add $g "<path id=\"$g.plinth.$n\" data-layer=\"decorations\" class=\"rm-f-paper rm-s-decoration\" d=\"M$(p 23 30) L$(p 14 30) A7,7 0 0 $s $(p 9 18) L$(p 18 9) A7,7 0 0 $s $(p 30 14) L$(p 30 23) A7,7 0 0 $s $(p 23 30) Z\"/>"; }
hall(){ pl $1 nw $2 $3 -1 -1 1; pl $1 ne $2 $3 1 -1 0; pl $1 sw $2 $3 -1 1 0; pl $1 se $2 $3 1 1 1
add $1 "<circle id=\"$1.column\" data-layer=\"decorations\" class=\"rm-f-paper rm-s-decoration\" cx=\"$2\" cy=\"$3\" r=\"3\"/>"; }
hall north-hall 1024 768; hall west-hall 832 1024; hall east-hall 1216 1024; hall south-hall 1024 1152
