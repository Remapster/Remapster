q(){ ./mgpy svgq.py "$@"; }
q labels --full; q leaders; q decor-check; ./mg compose 62/2 --preview --role decorator
./xi crop 62 2 280,780 780,1080 --zoom 3 --maps map | tail -1
./xi crop 62 2 1270,1030 1480,1120 --zoom 6 --maps map | tail -1
