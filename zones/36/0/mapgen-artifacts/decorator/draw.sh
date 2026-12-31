set -e
q="./mgpy svgq.py add"
$q ring '<circle id="platform-rim" data-layer="decorations" class="rm-s-decoration" cx="1024" cy="576" r="31"/>'
i=1; for p in "930 482" "1118 482" "930 670" "1118 670"; do set -- $p
$q ring "<circle id=\"ring-column-$i\" data-layer=\"landmarks\" class=\"rm-f-paper rm-s-building\" cx=\"$1\" cy=\"$2\" r=\"16\"/>"; i=$((i+1)); done
$q ring '<path id="spike-north" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1016,537 L1016,528 Q1022,514 1024,492 Q1026,514 1032,528 L1032,537 Z"/>'
python3 -I - > scratch/spikes.txt <<'P'
import math
P=[(1016,537),(1016,528),(1022,514),(1024,492),(1026,514),(1032,528),(1032,537)]
for n,a in(('east',120),('west',240)):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    q=['%d,%d'%(round(1024+(x-1024)*c-(y-576)*s),round(576+(x-1024)*s+(y-576)*c)) for x,y in P]
    print('<path id="spike-south-%s" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M%s L%s Q%s %s Q%s %s L%s Z"/>'%((n,)+tuple(q)))
P
while read -r l; do $q ring "$l"; done < scratch/spikes.txt
i=1; for p in "972 1346" "1076 1346" "972 1471" "1076 1471" "972 1553" "1076 1553"; do set -- $p
$q south-hall "<circle id=\"hall-column-$i\" data-layer=\"landmarks\" class=\"rm-f-paper rm-s-building\" cx=\"$1\" cy=\"$2\" r=\"8\"/>"; i=$((i+1)); done
# x, foot y, size: the largest crystal blocks of the height map
i=1; for p in "887 1447 1" "911 1498 1.08" "937 1552 1.08" "1137 1482 1" "1156 1460 0.92" "1089 1532 1.08" "1111 1580 0.92" "953 1596 0.95" "1083 1608 1"; do set -- $p
a=$(python3 -I -c "import sys;x,y,k=map(float,sys.argv[1:]);print('x=\"%g\" y=\"%g\" width=\"%g\" height=\"%g\"'%(round(x-10*k,1),round(y-30*k,1),round(20*k,1),round(32*k,1)))" $p)
$q south-hall "<use id=\"crystal-$i\" data-layer=\"decorations\" href=\"#rm-crystal\" $a/>"; i=$((i+1)); done
