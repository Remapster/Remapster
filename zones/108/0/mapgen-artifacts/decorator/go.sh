./mgpy scratch/build.py && ./mg compose 108/0 --preview --role decorator 2>&1|tail
./mgpy svgq.py labels --full; ./mgpy svgq.py leaders; ./mgpy svgq.py decor-check
./xi crop 108 0 420,60 1990,1800 --zoom 1 --maps map|tail -1;./xi crop 108 0 1100,560 1540,1000 --zoom 3 --maps map|tail -1;./xi crop 108 0 640,560 1060,1060 --zoom 3 --maps map|tail -1
