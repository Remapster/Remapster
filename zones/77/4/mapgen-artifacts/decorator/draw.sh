set -e
add(){ ./mgpy svgq.py add "$1" "$2"; }
base(){ add great-hall "<path id=\"base-$1\" data-layer=\"landmarks\" class=\"rm-s-decoration\" d=\"$2\"/>"; }
pil(){ add "$1" "<circle id=\"$2\" data-layer=\"landmarks\" class=\"rm-f-paper rm-s-decoration\" cx=\"$3\" cy=\"$4\" r=\"5\"/>"; }
base nw "M670,966 A16,16 0 0 1 686,950 L710,950 A16,16 0 0 1 721,977 L697,1001 A16,16 0 0 1 670,990 Z"
base ne "M818,966 A16,16 0 0 0 802,950 L778,950 A16,16 0 0 0 767,977 L791,1001 A16,16 0 0 0 818,990 Z"
base sw "M670,1082 A16,16 0 0 0 686,1098 L710,1098 A16,16 0 0 0 721,1071 L697,1047 A16,16 0 0 0 670,1058 Z"
base se "M818,1082 A16,16 0 0 1 802,1098 L778,1098 A16,16 0 0 1 767,1071 L791,1047 A16,16 0 0 1 818,1058 Z"
i=1
for p in "686 966" "710 966" "686 990" "802 966" "778 966" "802 990" "686 1082" "710 1082" "686 1058" "802 1082" "778 1082" "802 1058"; do set -- $p; pil great-hall base-pillar-$i $1 $2; i=$((i+1)); done
add hall-h8 '<circle id="round-base" data-layer="landmarks" class="rm-s-building" cx="1064" cy="1024" r="16"/>'
add hall-h8 '<circle id="round-base-pillar" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1064" cy="1024" r="6"/>'
h(){ n=1; for d in "-36 -36" "36 -36" "-36 36" "36 36"; do set -- $1 $2 $3 $d; pil $1 ${1#hall-}-pillar-$n $(($2+$4)) $(($3+$5)); n=$((n+1)); done; }
h hall-g4 904 544; h hall-j8 1384 1024; h hall-g12 904 1504
