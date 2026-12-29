i=0
while read a x y k; do i=$((i+1))
 v=$(./mgpy -c "k=$k;print('x=\"%.1f\" y=\"%.1f\" width=\"%.1f\" height=\"%.1f\"'%($x-16*k,$y-54*k,32*k,56*k))")
 ./mgpy svgq.py add $a "<use id=\"tree-$i\" href=\"#rm-conifer\" data-layer=\"decorations\" $v/>"
done <<L
nw-hall 909 894 1
ne-hall 1026 859 1
ne-hall 1082 913 .9
sw-hall 871 1038 .9
se-hall 1052 1034 .9
se-hall 1088 1078 .9
se-hall 1151 1105 .9
L
./mgpy svgq.py add prison-tunnels '<circle id="barred-jar" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="1310" cy="1197" r="4"/>'
