cd .
./mgpy scratch/make.py && ./mgpy svgq.py lint | grep -v ledge; ./mg compose 54/10 --preview | tail -5
for b in "470,490 950,1090" "940,490 1420,1090" "430,1060 950,1600" "940,1060 1460,1600"; do set -- $b; ./xi crop 54 10 $1 $2 --zoom 2 --maps map | grep '\.png' >/dev/null; done
