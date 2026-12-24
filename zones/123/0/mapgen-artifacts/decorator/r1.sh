cd .
cp scratch/decor.r0.svg out/decor.svg; cp scratch/labels.r0.json out/labels.json
./mgpy scratch/r1.py && ./mg compose 123 --preview --role decorator && ./mgpy svgq.py labels --full; ./mgpy svgq.py leaders|head -3;./mgpy svgq.py decor-check
./xi crop 123 0 1200,800 1500,1140 --zoom 4 --maps map|tail -1; ./xi crop 123 0 520,1340 880,1660 --zoom 4 --maps map|tail -1
