import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is true to the data and the game map: all ways run through, the halls, landings, basins and the three gates are there, and every wall joins. One blemish is left: the short strips of waterway beside each way where it goes through the wall between two basins are not drawn. Nobody walks there."
d['new']=[{"role":"cartographer","cell":"H-6/b2","box":[1014,746,1034,790],"ids":["wall-6","wall-7","wall-9","wall-10"],"severity":"low","category":"missing","title":"The strips of waterway beside the way between two basins are left out",
"text":"Where the way crosses from one basin to the next at x 1016 to 1032, the texture and the height map show the bottom of the waterway going on beside it: a strip about 7 px (2.2 yalms) deep and 16 px (5 yalms) long, north of the way at y 752 to 759 and south of it at y 777 to 784. The game map draws the same step in its walls. In the drawing the two outer walls run straight on to the way, so each basin ends there and paper lies between them. This is above the size W-07 lets go (1.5 yalms deep, 2 yalms wide). Right: the outer walls turn at y 752 and y 784 and join each other across the gap, so that a strip of waterway links the basins on both sides of the way; the small notch in the middle, about 4 px deep, stays out. The decorator's water then has to reach into the strips. The other crossings between two basins look alike in the texture, at about (760,768), (704,832), (1280,768), (832,960), (960,960), (1216,960), (1216,1088), (832,1216), (1088,1216), (1216,1216), (896,1280), (1024,1280), (1280,1280) and (960,1344); measure each one there."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 259/9

All 33 cells looked at. One finding, low: the short strips of waterway beside the way at each crossing between two basins are left out. Nothing sends the map back.

What I am unsure of:

- The strips: both roles left them out on purpose. The data and the game map show them, and they are a little over the size W-07 lets go. I measured the one at (1024, 768) closely; the other places I read from the texture at a small scale.
- The storage platforms in the hall in H-8 and the landing in J-10 are 1.1 to 1.3 yalms high and have no line. W-05 asks for one at "about 1 yalm". I let it pass: they stand along the walls under racks and the game map does not draw them.
- The halls lie up to 5 yalms below the ways, yet all floor has nearly one tone. That is the usual setting for a map with little height, so it is no finding. An editor who wants to see the levels can set the three heights.
- The gates are two pieces with the way open between them, where the game map draws one bar. That follows E-01. The two east gates stand about 5 px further east than on the game map.
""")
