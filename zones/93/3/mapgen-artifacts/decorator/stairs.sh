p(){ # id x0 x1 y...
 id=$1; a=$2; b=$3; shift 3; n=1; for y in "$@"; do ./mgpy svgq.py add decks-west "<path id=\"stairs-west.$id-$n\" class=\"rm-s-stair\" data-layer=\"stairs\" d=\"M$a,$y L$b,$y\"/>"; n=$((n+1)); done; }
p 1 1012 1020 1053 1057 1061
p 2 1020 1027 1049 1053 1057 1061 1065
p 3 1027 1034 1040 1044 1048 1052 1056
p 4 1034 1039 1042 1046 1050
