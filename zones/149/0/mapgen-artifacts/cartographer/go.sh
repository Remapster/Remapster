set -e
./mgpy scratch/draw.py | grep odd || true
./mgpy svgq.py traced adopt --max 4 | tail -1
./mg compose 149 --preview 2>&1 | tail -20; ./mgpy svgq.py finish > scratch/finish.txt 2>&1 || true
cut -c1-260 scratch/finish.txt | head -45
./xi crop 149 0 420,630 1620,1480 --zoom 2 --maps map | grep png
