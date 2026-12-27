add(){ ./mgpy svgq.py add "$1" "<polyline id=\"$2\" data-layer=\"stairs\" class=\"rm-s-stair\" points=\"$3\"/>"; }
for i in 1 2 3 4 5; do
 o=$(( (i-1)*5 ))
 add north-room stair-north-high-$i "1114,$((830-o)) 1126,$((830-o))"
 add north-room stair-north-low-$i "$((1110-o)),794 $((1110-o)),806"
 add east-room stair-east-high-$i "$((1220+o)),1178 $((1220+o)),1190"
 add east-room stair-east-low-$i "1242,$((1174-o)) 1254,$((1174-o))"
 add south-room stair-south-high-$i "858,$((1284+o)) 870,$((1284+o))"
 add south-room stair-south-low-$i "$((872+o)),1306 $((872+o)),1318"
done
