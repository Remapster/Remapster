./mgpy scratch/draw.py | tail -8 && ./mg compose 121 --preview | tail -1; ./mgpy svgq.py lint; ./mgpy svgq.py reach | head -12
for b in "540,520 940,1000" "540,960 940,1290" "860,880 1260,1290" "1140,830 1540,1240" "1100,1180 1420,1640" "580,1260 1240,1550"; do ./xi crop 121 0 $b --zoom 2 --maps map,walkable >/dev/null 2>&1; done
