./mgpy scratch/r0_labels.py && ./mg compose 111/0 --preview --role decorator 2>&1 | tail -5
./mgpy svgq.py labels --full; ./mgpy svgq.py leaders
./xi crop 111 0 500,680 1450,1480 --zoom 1 --maps map
