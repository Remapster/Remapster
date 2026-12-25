./mgpy scratch/build.py && ./mg tone 26/1 --lowest 6 --main 36.15 --highest 126 && ./mg compose 26/1 --preview; ./mgpy svgq.py finish > scratch/finish.txt; head -45 scratch/finish.txt | cut -c1-600
./xi crop 26 1 860,740 1580,1380 --zoom 2 --maps map --ruler | tail -1;./xi crop 26 1 860,740 1580,1380 --zoom 2 --maps texture-overlay:town --ruler | tail -1
