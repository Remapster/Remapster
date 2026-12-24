cd .
./mgpy scratch/draw.py && ./mgpy svgq.py traced adopt | head -1; ./mg compose 50 --preview 2>&1 | tail -1; ./mgpy svgq.py finish > scratch/fin.txt; sed -n 1,6p scratch/fin.txt
