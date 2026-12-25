cd .
./mgpy scratch/draw.py && ./mgpy svgq.py split-hidden wall-tfa719 wall-ta2ab9 wall-tdbb52 wall-tdccf3 wall-t556ee wall-t1095a $(cat scratch/ids) >/dev/null
./mgpy svgq.py list --box 895 990 926 1056 --layer walls
for i in $(grep -o 'wall-t\(fa76e\|833e9\|dccf3\|556ee\)\.[0-9]' out/drawing.svg | sort -u); do ./mgpy svgq.py set $i data-layer=walls-hidden >/dev/null; done
./mg compose 237/0 --preview 2>&1 | tail -30
./xi crop 237 0 620,880 1060,1170 --zoom 4 --maps map | tail -1;  ./xi crop 237 0 1000,870 1500,1180 --zoom 3 --maps map | tail -1
