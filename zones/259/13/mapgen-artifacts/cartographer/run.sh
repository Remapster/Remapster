ids=$(./mgpy scratch/build.py $1 | tail -1); echo $ids
./mgpy svgq.py split-hidden $ids
./mg compose 259/13 --preview; ./mgpy svgq.py finish | head -12; ./mg tone 259/13
