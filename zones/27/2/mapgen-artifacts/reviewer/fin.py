import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clear and true to the data: all halls, tunnels, doors and the two passages to 27/1 are open, walls join, and the floor the game map leaves out is there. The six hall ladders were checked, five of them in 3D by this review. One blemish is left: thin lines beside the bridges that stand for a low kerb."
d['new']=[{"role":"decorator","cell":"F-6/c3","box":[750,770,786,894],
"ids":["parapet-pit-hall-north","parapet-pit-hall-south","parapet-pit-hall-east"],
"severity":"low","category":"design","title":"Kerb ends beside the bridges are drawn as lines on open floor",
"text":"At the ends of the three bridges between the pits, two thin lines run on 18 px over the hall floor. They stand for the ends of the bridge's edging, which is a kerb: at 755,784 it is at 0.46 yalm and the floor beside it at -0.20 and -0.07, so about 0.5 to 0.7 yalm high. Kerbs and steps under about 1 yalm have no line (W-05), and the game map shows none here. On the whole map they read as loose walls that narrow the way round the pits. Right is: the pit outlines alone mark the bridge, and these three paths, parapet-pit-hall-north, parapet-pit-hall-south and parapet-pit-hall-east, are gone. Nothing else changes. Also in: F-7, F-9, F-10, I-7, J-7."}]
json.dump(d,open(p,'w'),indent=1)
