set -e
add(){ ./mgpy svgq.py add "$1" "$2"; }
lift(){ add $1 "<circle id=\"lift-$2-kerb\" data-layer=\"landmarks\" class=\"rm-s-detail\" cx=\"$3\" cy=\"896\" r=\"19\"/>"
add $1 "<circle id=\"lift-$2-platform\" data-layer=\"landmarks\" class=\"rm-s-detail\" cx=\"$3\" cy=\"896\" r=\"9\"/>"
add $1 "<path id=\"lift-$2-cross\" data-layer=\"landmarks\" class=\"rm-s-detail\" d=\"M$(($3-9)),896 L$(($3+9)),896 M$3,887 L$3,905\"/>"; }
drop(){ x=$3; y=$4
add $1 "<path id=\"drop-$2-line\" data-layer=\"decorations\" class=\"rm-s-decoration rm-c-one_way\" d=\"M$((x-8)),$((y-8)) L$((x+8)),$((y-8)) L$((x+8)),$((y+8)) L$((x-8)),$((y+8)) Z\"/>"
add $1 "<polygon id=\"drop-$2-arrow\" data-layer=\"decorations\" class=\"rm-f-one_way\" points=\"$((x-5)),$((y+11)) $((x+5)),$((y+11)) $x,$((y+19))\"/>"; }
lift west-halls west 960; lift east-halls east 1088
drop west-halls u 800 864; drop west-halls t 864 928; drop east-halls w 1184 864; drop east-halls v 1248 928
