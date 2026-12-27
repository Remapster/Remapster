cd .
./mgpy scratch/write.py && ./mgpy svgq.py traced adopt --max 3 >/dev/null; ./mg compose 101/0 --preview 2>&1| tail -14 | cut -c1-400; ./xi crop 101 0 600,430 1500,1560 --zoom 2 --maps map | tail -1; ./xi crop 101 0 600,430 1500,1560 --zoom 2 --maps gamemap-overlay | tail -1
