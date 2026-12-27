./mgpy svgq.py set basin-round-base "d=M945,1014 H965 V1034 H945 Z"
./mgpy svgq.py set basin-north-base "d=M972,972 H992 V992 H972 Z"
./mgpy svgq.py set basin-round-water class=rm-s-decoration
./mgpy svgq.py set basin-north-water class=rm-s-decoration
./mgpy svgq.py set drop-west-hall x=934 y=1040 "transform=rotate(180 978 1061)"
./mg compose 72/6 --preview --role decorator
./mgpy svgq.py labels --full; ./mgpy svgq.py decor-check; ./mgpy svgq.py reach | head -8
grep 'basin-\|drop-' out/decor.svg
./xi crop 72 6 890,950 1180,1220 --zoom 5 --maps map
