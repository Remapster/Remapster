./mgpy scratch/build.py
./mgpy svgq.py finish > scratch/fin.txt 2>&1
./mg compose 66/7 --preview > scratch/comp.txt 2>&1; tail -15 scratch/comp.txt
for m in map texture-overlay:below-bridges; do ./xi crop 66 7 820,750 1230,1320 --zoom 4 --maps $m --out scratch >/dev/null; done
