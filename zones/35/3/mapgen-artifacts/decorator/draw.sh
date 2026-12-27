set -e
ring(){ # area id x y
 ./mgpy svgq.py add $1 "<circle id=\"$2\" data-layer=\"landmarks\" class=\"rm-f-paper rm-s-building\" cx=\"$3\" cy=\"$4\" r=\"7\"/>"
 ./mgpy svgq.py add $1 "<circle id=\"$2-inner\" data-layer=\"landmarks\" class=\"rm-s-decoration\" cx=\"$3\" cy=\"$4\" r=\"3\"/>"
}
ring north-wing ring.north.west 890 576
ring north-wing ring.north.east 1158 576
ring west-wing ring.west.north 512 826
ring west-wing ring.west.south 512 1094
ring east-wing ring.east.north 1536 826
ring east-wing ring.east.south 1536 1094
ring south-west-wing ring.south-west.west 634 1536
ring south-west-wing ring.south-west.east 902 1536
ring south-east-wing ring.south-east.west 1146 1536
ring south-east-wing ring.south-east.east 1414 1536
ring middle-building ring.middle 1024 1088
n=1
for y in 881 906 918 938 950 970; do for x in 1016 1032; do
 ./mgpy svgq.py add middle-building "<circle id=\"column.$n\" data-layer=\"decorations\" class=\"rm-f-ink_deco\" cx=\"$x\" cy=\"$y\" r=\"2\"/>"; n=$((n+1)); done; done
