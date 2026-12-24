cd .
./mgpy scratch/build.py && ./mgpy scratch/labels.py && ./mg compose 123 --preview --role decorator && ./mgpy svgq.py labels --full; ./mgpy svgq.py leaders; ./mgpy svgq.py decor-check
./xi crop 123 0 330,380 1950,1700 --maps map | tail -1
