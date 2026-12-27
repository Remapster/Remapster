./mgpy -W ignore scratch/write.py | tail -1
ids=($(./mgpy svgq.py split-hidden --box 770 1010 1080 1120 | grep -oP 'note: \Kwall-[^:]+')); ./mgpy svgq.py split-hidden "${ids[@]}" | grep -c added
./mg compose 266 --preview | tail
./mgpy svgq.py reach | grep "exit z"; ./mgpy svgq.py lint | grep -v "loose end:"
./xi crop 266 0 200,520 1800,1760 --zoom 1 --maps map | tail -1
