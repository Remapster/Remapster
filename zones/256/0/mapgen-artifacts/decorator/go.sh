./mgpy scratch/labels.py && ./mgpy scratch/build.py && ./mg compose 256 --preview --role decorator 2>&1 | tail -30; ./mgpy svgq.py labels --full; ./mgpy svgq.py leaders
