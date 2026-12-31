import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The round hall, its six basins, five bridges, the alcove and both stepped ramps stand where the heights and the 3D view have them, and every way reads clearly. Only the two short ways past the cut ramp ends are untidy on their inner side."
d['new']=[
{"role":"cartographer","cell":"J-12/b1","box":[1238,1474,1280,1524],"ids":["floor-3"],"severity":"medium","category":"wrong",
 "title":"The way down to 242/102 has a loose dashed stub instead of its inner side",
 "text":"The inner edge of floor-3 leaves the ramp's wall at (1273,1477) and cuts across to (1243,1519). So a wedge of bare paper lies between the ramp and its wall, from (1273,1477) to (1252,1494), and compose hangs a short bent dashed line on the corner of the basin at (1252,1494), down to about (1243,1518). It reads as a stray mark, not as the side of the way. In the heights and the 3D view the way keeps the curve of the ramp, with the parapet along its inner side. Right: the floor lies against wall-t2088a up to (1252,1494) with no paper between, and past it the inner side goes on in the curve of the ramp, or the way ends there. The handoff east-ramp-side says that floor laid right along the basin lets the fade wipe out the basin's edge, so a shorter way, cut square to the ramp at about (1252,1494), is worth a try. The dashes on the outer side are right: a wall on an arch crosses over the way there. Also in: J-11."},
{"role":"cartographer","cell":"F-12/c2","box":[752,1476,830,1590],"ids":["floor-2"],"severity":"medium","category":"wrong",
 "title":"The way up to 242/104 fades sideways and wears the basin's wall",
 "text":"On floor-2 the light floor stops at an upright, curved edge at about x 780, from (782,1488) to (782,1540), while on the outer side it runs on to about (740,1580). So the ramp looks bitten off beside the half dome, and its fade does not run along the ramp. The same fade frays the line of wall-4 between about (815,1510) and (826,1518). In the 3D view the steps go on up at full width, with a parapet on the inner side. Right: the floor keeps its full width between wall-t2088a and the outer wall and fades evenly along the ramp, square to it, and the wall of the basin stays whole. A shorter way that ends before (796,1494), where the basin begins, may do it."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 242/103, Heavens Tower, Second Floor

The map is sound. Two findings, both for the cartographer: the inner sides of the short ways past the cut ramp ends (J-12 and F-12).

## Routes

- 242/102 by the east ramp to the hall (J-12, K-12, K-11, K-10): the ramp reads as stairs and is open at its top step. Raised: the loose dashed stub at the ramp's lower end.
- Hall to 242/104 by the north and west ramp (H-7, H-6, G-6, F-7, E-8, E-9, E-10, E-11, F-12): one way without a branch, lighter as it climbs. Raised: the lopsided fade at its upper end.
- East ramp to west ramp through the hall (K-10, K-9, J-9, I-9, H-8, H-7): open all the way.
- Hall to the alcove with the beds (I-9, I-8, J-8, K-8, I-7): the gap in the low wall and both open ends by the outer wall are real, seen in the heights and in 3D.
- Middle of the hall and the five bridges (H-10, F-8, E-10, F-11, H-12, J-11): four end at a closed half dome, the south-east one at a parapet. No way leads on, and the lines say so.

## The checks

- lint names four free wall ends: (1150,840) and (1384,1040) are the ends of the alcove wall, (1024,876) and (1376,1228) the short walls beside the top steps. All four are so in the heights.
- drops: the three of 0.8 yalm are the beds; the 13.1 yalm one is the wedge south of the hall, no floor of this map. The two with a line just off lie at the cut end of the west ramp and at the roofs of 242/102.
- reach: the two doors without floor belong to 242/102 and 242/104, as the handoffs way-102-below and way-104-above say.

## Unsure

- The basins are green because the floor data has deep water in them. The pictures show dry dark stone, so somebody who has seen them in the game should confirm it.
- The east ramp goes down 5 yalms with no darker tone. The program's smallest range of heights causes that, and the stair lines still show the ramp.
- The zone has no game map for this floor, so landmarks were held against the 3D view only.
""")
