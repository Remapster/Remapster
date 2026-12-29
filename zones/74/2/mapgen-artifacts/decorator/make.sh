set -e
i=1
for k in 950 955 960 965 970; do m=$((2048-k))
./mgpy svgq.py add northwest-corridor "<path id=\"stair-north-$i\" class=\"rm-s-stair\" data-layer=\"stairs\" d=\"M1018,$k L1030,$k\"/>"
./mgpy svgq.py add southeast-corridor "<path id=\"stair-south-$i\" class=\"rm-s-stair\" data-layer=\"stairs\" d=\"M1018,$m L1030,$m\"/>"
./mgpy svgq.py add southwest-corridor "<path id=\"stair-west-$i\" class=\"rm-s-stair\" data-layer=\"stairs\" d=\"M$k,1018 L$k,1030\"/>"
./mgpy svgq.py add northeast-corridor "<path id=\"stair-east-$i\" class=\"rm-s-stair\" data-layer=\"stairs\" d=\"M$m,1018 L$m,1030\"/>"
i=$((i+1)); done
for a in "southwest 860" "southeast 1116"; do set -- $a
x=$(($2-29)).4
./mgpy svgq.py add $1-hall "<use id=\"one-way-$1\" data-layer=\"decorations\" href=\"#rm-one-way\" x=\"$x\" y=\"1198.35\" width=\"72.8\" height=\"26\" transform=\"rotate(90 $2 1212)\"/>"
done
