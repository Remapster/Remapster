D='class="rm-s-stair" data-layer="stairs"'
s=""; for x in 950 955 960 965 970; do s="$s<path id=\"stairs.corridor-$x\" $D d=\"M$x,950 L$x,970\"/>"; done
./mgpy svgq.py add corridor "$s"
t=""
for p in "l 982 1066" "j 1066 1066" "south 1024 1092"; do set -- $p
t="$t<path id=\"teleporter-$1-base\" data-layer=\"landmarks\" class=\"rm-f-paper rm-s-decoration\" d=\"M$(($2-9)),$(($3-9)) h18 v18 h-18 Z\"/><circle id=\"teleporter-$1-disc\" data-layer=\"landmarks\" class=\"rm-s-decoration\" cx=\"$2\" cy=\"$3\" r=\"5\"/>"
done
./mgpy svgq.py add teleporter-hall "$t"
