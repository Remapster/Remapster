for s in label.exit.city label.exit; do echo "== $s"
./mgpy svgq.py labelspot --text 'Windurst\nWalls' --type exit --style $s --at 890 1140 --area 740 900 1250 1225 --radius 300 -n 4
done
