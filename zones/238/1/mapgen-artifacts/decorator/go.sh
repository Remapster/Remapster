cd .
./mgpy "$PWD/scratch/build.py" && ./mg compose 238/1 --preview --role decorator && ./mgpy svgq.py labels --full; ./mgpy svgq.py leaders; ./mgpy svgq.py decor-check
./xi crop 238 1 64,250 1984,1850 --maps map | tail -1
