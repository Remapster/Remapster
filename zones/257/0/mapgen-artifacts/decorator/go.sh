cd .
./mgpy scratch/build.py && ./mgpy svgq.py decor-check; ./mgpy svgq.py labels --full; ./mgpy svgq.py leaders; ./mg compose 257 0 --preview --role decorator 2>&1 | tail -30 ; ./xi crop 257 0 A-1 O-15 --zoom 1 --maps map | tail -1
