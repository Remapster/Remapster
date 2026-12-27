i=1
for p in northwest-tunnels:9 west-tunnels:10 west-tunnels:11 southwest-tunnels:12 northeast-tunnel:13 southeast-tunnel:7 southeast-tunnel:8; do
 a=${p%:*}; w=${p#*:}
 d=$(grep "id=\"wall-$w\"" drawing.svg | grep -o ' d="[^"]*"')
 ./mgpy svgq.py add $a "<path id=\"lava-pit-$i\" data-layer=\"water\" class=\"rm-f-canopy\"$d/>"
 i=$((i+1))
done
