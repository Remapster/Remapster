for y in 936 937 938 939; do for x in 1270 1274 1278 1282 1286 1290 1294; do ./mgpy svgq.py label set region.vomp-hill "label.offset=[$((x-1200)),$((y-1070))]" >/dev/null; echo "$x $y: $(./mgpy svgq.py labels | grep -m1 vomp-hill)"; done; done
./mgpy svgq.py label set region.vomp-hill label.offset=[78,-129]
