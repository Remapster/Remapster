./mgpy scratch/place.py && ./mg compose 114/0 --preview --role decorator 2>&1 | tail -3
./mgpy svgq.py labels --full | grep -A9 -E '^exit.*z36[68ac]'; ./mgpy svgq.py leaders | head -40
./xi crop 114 0 704,960 1344,1472 --zoom 2 --maps map | tail -1
./xi crop 114 0 1150,660 1550,900 --zoom 3 --maps map | tail -1
