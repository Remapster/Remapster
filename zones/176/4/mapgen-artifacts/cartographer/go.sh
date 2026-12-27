./mgpy scratch/build.py >/dev/null && ./mg compose 176/4 --preview | tail -15
./mgpy svgq.py finish | sed -n '1,14p'
./xi crop 176 4 450,500 1750,1550 --zoom 1 --maps map,texture-overlay | tail -1
