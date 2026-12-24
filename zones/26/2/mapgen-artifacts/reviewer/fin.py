import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map follows the game map closely and has true shapes: every way is open, all exits, pillars, bridges, the altar and all names are there and at the right place. Two blemishes remain: the lower way has the same tone as the walkway over it, and one small jog stands in a wall of the ring hall."
d["new"]=[
{"role":"cartographer","cell":"F-9/d2","box":[786,1080,870,1220],"ids":["floor-10","floor-11"],"severity":"low","category":"readability",
 "title":"The fishing cave has the same tone as the walkway 15 yalm above it",
 "text":"The fishing cave and its two passages lie at about 11 to 13 yalm, the west walkway beside and over them at about 27. Both have the same plain tone in the finished map (234, 200, 131), so only the lines tell which is lower; a player may take the cave for floor on the walkway's level. H-01 wants lower floor darker. No heights are set: one step of tone is 15 yalm now, and the cave lies only about 11 below the main floor (23.48). Try the tone's lowest height nearer to the map, for example -6.5, the closest the 30 yalm minimum allows; a step is then 7.5 yalm and the cave should get a darker shade. Keep the main floor plain, and the cave lighter than its water (H-05). Also in: F-8, G-8, G-9, F-10, G-10."},
{"role":"cartographer","cell":"H-8/b4","box":[1010,1056,1044,1074],"ids":["wall-tbac63","wall-6"],"severity":"low","category":"design",
 "title":"Small jog where the northwest road meets the ring hall",
 "text":"wall-tbac63 ends in a square step, from (1016, 1062) straight down to (1016, 1069), where wall-6 begins. It is the post of the gate frame there, about 2 yalms, and the wall is natural rock beside it. The game map draws one soft bend, so the step reads as a kink. Right would be: wall-tbac63 runs on in a slant to about (1024, 1068) and meets wall-6 there, sharing the end point, with the floor's edge along it. The way itself is open and stays as wide."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
assert len(d["coverage"])==27
