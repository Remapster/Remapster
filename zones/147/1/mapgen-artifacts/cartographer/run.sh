cd .
./mgpy scratch/build.py 2>/dev/null | grep -E 'far|outer'; ./mgpy svgq.py traced adopt >/dev/null; ./mg compose 147/1 --preview | tail -20; ./mgpy svgq.py finish > scratch/fin.txt; sed -n '1,/^== doors/p' scratch/fin.txt | grep -v 'not a split'
