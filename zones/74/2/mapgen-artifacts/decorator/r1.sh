set -e
A(){ ./mgpy svgq.py add "$1" "$2" >/dev/null; }
plat(){ A $1 "<rect id=\"$2.platform\" class=\"rm-f-paper rm-s-building\" data-layer=\"landmarks\" x=\"$(($3-10))\" y=\"$(($4-10))\" width=\"20\" height=\"20\"/>"
A $1 "<circle id=\"$2.disc\" class=\"rm-f-paper rm-s-decoration\" data-layer=\"landmarks\" cx=\"$3\" cy=\"$4\" r=\"5\"/>"; }
for h in "northwest-hall 896 896" "northeast-hall 1152 896" "southwest-hall 896 1152" "southeast-hall 1152 1152"; do set -- $h
plat $1 $1 $2 $3; i=1
for d in "-18 -18" "18 -18" "-18 18" "18 18"; do e=($d)
A $1 "<circle id=\"$1.column-$i\" class=\"rm-f-paper rm-s-decoration\" data-layer=\"landmarks\" cx=\"$(($2+${e[0]}))\" cy=\"$(($3+${e[1]}))\" r=\"6\"/>"; i=$((i+1)); done; done
plat crossing crossing 1024 1024; i=1
for d in "1016 1016" "1032 1016" "1016 1032" "1032 1032"; do e=($d)
A crossing "<circle id=\"crossing.pillar-$i\" class=\"rm-f-ink\" data-layer=\"landmarks\" cx=\"${e[0]}\" cy=\"${e[1]}\" r=\"3\"/>"; i=$((i+1)); done
for a in "southwest 860 1792" "southeast 1116 2304"; do set -- $a
A $1-hall "<use id=\"one-way-$1-east\" data-layer=\"decorations\" href=\"#rm-one-way\" x=\"$(($2-29)).4\" y=\"1198.35\" width=\"72.8\" height=\"26\" transform=\"translate($3 0) scale(-1 1) rotate(90 $2 1212)\"/>"
done
