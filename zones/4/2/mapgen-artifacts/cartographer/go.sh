cd .
./mgpy scratch/build.py && ./mg compose 4/2 --preview | tail -15 && ./mgpy svgq.py finish | head -${1:-90}; ./xi crop 4 2 760,900 1260,1410 --zoom 3 --maps map --ruler | tail -1; ./xi crop 4 2 760,900 1260,1410 --zoom 3 --maps texture-overlay --ruler | tail -1;  ./xi crop 4 2 560,560 1500,1480 --zoom 2 --maps map | tail -1
