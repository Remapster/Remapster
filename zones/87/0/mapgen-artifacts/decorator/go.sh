./mgpy scratch/gen.py && ./mg compose 87 --preview --role decorator 2>&1 | tail -8; ./xi crop 87 0 64,64 1984,1984 --zoom 1 --maps map|tail -1
./mgpy svgq.py labels --full; ./mgpy svgq.py leaders; ./mgpy svgq.py decor-check
