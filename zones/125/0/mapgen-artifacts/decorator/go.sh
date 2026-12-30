cd .
./mgpy scratch/r0.py && ./mg compose 125/0 --preview --role decorator 2>&1 | tail -4
./mgpy svgq.py labels | head -40; ./mgpy svgq.py leaders; ./mgpy svgq.py decor-check
for b in "360,320 1240,1100" "960,840 1880,1360" "60,1000 700,1640"; do ./xi crop 125 0 $b --zoom 2 --maps map | tail -1; done
grep -o '>Map #[^<]*' preview/map.svg
