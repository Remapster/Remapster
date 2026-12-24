cd .
./mgpy scratch/draw.py; ./mg tone 244 --main 0 --lowest -30 --highest 90 | tail -1
./mg compose 244 --preview | tail -5
./mgpy svgq.py finish | head -6
./mgpy svgq.py room 443 | head -20
./xi crop 244 0 760,600 1080,980 --zoom 3 --maps map | grep png
