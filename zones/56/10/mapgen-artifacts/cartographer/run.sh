set -e
./mgpy scratch/emit.py 
./mgpy svgq.py traced adopt | head -6; ./mgpy svgq.py lint
./mgpy svgq.py rm wall-28
./mg compose 56/10 --preview
./xi crop 56 10 700,840 1430,1490 --zoom 2 --maps map | tail -1
