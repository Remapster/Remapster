./mgpy scratch/draw.py
ids=$(./mgpy svgq.py split-hidden --box 828 830 1144 1080 | grep -o 'note: [a-z]*-[a-z0-9]*' | cut -c7- | sort -u | grep -E 'ledge|wall-t')
./mgpy svgq.py split-hidden $ids | tail -1
./mgpy svgq.py finish > scratch/finish.txt; head -14 scratch/finish.txt; grep -E '^  island' scratch/finish.txt; sed -n '/== drops/,$p' scratch/finish.txt
./mg compose 66/4 --preview | tail -5; ./xi crop 66 4 780,720 1330,1270 --zoom 3 --maps map | tail -1
