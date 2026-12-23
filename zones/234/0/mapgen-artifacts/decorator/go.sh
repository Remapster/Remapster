./mgpy scratch/build.py && ./mgpy scratch/labels.py && ./mg compose 234/0 --preview --role decorator | tail -20
./mgpy svgq.py labels --full; ./mgpy svgq.py leaders | head -1; ./mgpy svgq.py decor-check | head -1
./xi crop 234 0 64,300 1984,1600 --maps map | tail -1
./xi crop 234 0 800,600 1540,1360 --zoom 2 --maps map | tail -1
./xi crop 234 0 440,520 1000,1200 --zoom 2 --maps map | tail -1
