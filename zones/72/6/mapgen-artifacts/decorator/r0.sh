./mgpy svgq.py rm stair-climb-1083 stair-climb-1088 stair-climb-1093
for x in 1082 1086 1090 1094; do ./mgpy svgq.py add corridor "<line id=\"stair-climb-$x\" data-layer=\"stairs\" class=\"rm-s-stair\" x1=\"$x\" y1=\"1013\" x2=\"$x\" y2=\"1035\"/>"; done
./mgpy svgq.py set drop-west-hall x=935 y=1037 "transform=rotate(180 979 1058)"
./mgpy svgq.py label set exit.zone_line:z20c 'label.offset=[-36,76]' arrow.gap=32 arrow.length=40 "note=gamemap: printed at (1084, 1218), in two lines; moved up so that both stay between two grid lines"
./mg compose 72/6 --preview --role decorator
./mgpy svgq.py labels --full; ./mgpy svgq.py decor-check
./xi crop 72 6 880,930 1260,1240 --zoom 4 --maps map
./xi crop 72 6 0,0 2048,2048 --maps map
