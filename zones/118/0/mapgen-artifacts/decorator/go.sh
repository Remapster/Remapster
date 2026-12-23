cd .
./mgpy scratch/build.py && ./mg compose 118 --preview --role decorator; ./mgpy svgq.py labels --full; ./mgpy svgq.py leaders; ./mgpy svgq.py decor-check; ./xi crop 118 0 100,440 1800,1840 --zoom 1 --maps map | tail -1
