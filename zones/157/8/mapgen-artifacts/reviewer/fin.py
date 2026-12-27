import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The eighth floor reads at once: hall, middle block, corridor, round room and four spiral stairs stand as on the game map, with true shapes. "
"Every way is open, every wall joins, and the drops round the stairs have their lines. Only two small blemishes at the fade of the northwest stair are left, both for compose.")
d['coverage']['F-6']="stair down to 157/7 fades out past the cut, treads stop before the fade; two small blemishes of the fade, at the rim and at the top of the round middle"
d['new']=[
{"role":"compose","cell":"F-6/d3","box":[819,776,833,808],"ids":["floor-2","wall-1"],"severity":"low","category":"readability",
"title":"A pale strip with a stepped edge is left beside the rim, where the way fades",
"text":"On the west side of wall-1, from about y 777 to 800, the floor of the way to 157/7 stays pale in a strip 2 to 3 px wide, while the floor beside it has faded to paper. The strip ends in small square steps. It shows from zoom 6 on. Right is a fade that runs evenly up to the wall line, with no strip."},
{"role":"compose","cell":"F-6/d4","box":[825,809,835,816],"ids":["wall-1","floor-2"],"severity":"low","category":"design",
"title":"The ring round the stair's middle pales and ends in a square cut just before it joins",
"text":"compose carries the wall round the northwest side of the stair's round middle, along floor-2. Its last 5 px, near 830,812, go pale in the fade and dark again, and the end is cut square with a small notch where it should run into wall-1 at 836,813. Right is a line of even strength that ends inside wall-1 (W-04)."}]
json.dump(d,open(p,'w'),indent=1)
