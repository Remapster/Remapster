./mgpy scratch/build.py >/dev/null 2>&1; ./mgpy scratch/write.py && ./mgpy svgq.py traced adopt | grep -c -- '->'; ./mg compose 51/0 --preview 2>&1 | tail -3
./mgpy svgq.py reach 2>&1 | cut -c1-250 | grep -E 'NOT|island|to look'; ./xi crop 51 0 300 380 1760 1860 --maps map | grep views
