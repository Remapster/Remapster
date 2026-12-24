./mgpy scratch/write.py && ./mgpy svgq.py traced adopt --max 4 | tail -4
./mg compose 106 --preview 2>&1 | tail -3
./mgpy svgq.py lint | tail -12; ./mgpy svgq.py reach | grep -v 'not a split'
for b in "400,870 880,1110" "840,860 1100,1220" "1190,1030 1540,1220" "1330,350 1500,780"; do ./xi crop 106 0 $b --zoom 3 --maps map | tail -1; done
./xi crop 106 0 400,870 880,1110 --zoom 3 --maps floorplan --ids drawing|tail -1
./xi crop 106 0 380,340 1720,1640 --zoom 1 --maps gamemap-overlay --ids drawing|tail -1
