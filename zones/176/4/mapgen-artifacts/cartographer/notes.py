import json
p='out/handoff.json'; h={e['id']:e for e in json.load(open(p))}
P=json.load(open('scratch/ponds.json')); dr=["decorator","reviewer"]
q=lambda r:'M'+' L'.join(f'{x},{y}' for x,y in r)+' Z'
h['crossing-ledges']['text']+=" At the foot of each lies a pond (ponds), with rock slope between ledge and water, which stays floor. The red arrows stay."
h['passage-ledge']['text']="The way to 176/5 ends in a ledge at its north end, about 10 yalm down to the big chamber. The game map has neither the way nor the ledge; the floor data has both. Its bed is deep water with a narrow bank on each side (ponds). The middle of the way has no floor on purpose: people wade there, so what svgq.py reach says about it is no mistake. The water and its two light shore lines run on past the cut to y 1132, and the floor there is only the two banks."
h['south-west-pool'].update(applies_to={"box":[615,1375,705,1498]},text="The pool in the south-west chamber is larger now: the dark pebble ground north of the trench is deep water in the floor data too (E-11 in the brief's table of hollows, W-12), so pool and pebbles are one pond with one outline. wall-120 is an open line now: its old north side lay in the water and is gone. In the north people wade in over a light shore line, in the west ledge-122 is the edge. The pond the decorator drew before fills only the southern part: take the new outline from pond-outlines. The narrow rock rim along the east side is left out.")
h['bank-by-pool']['text']="ledge-122 is a drop of 2.8 yalm from the rock in the west to the pool in the east. At its north end, (636,1413), the light shore line begins: the ground slopes evenly there and people walk round it both ways, so it needs no red arrow."
e=h.pop('hall-room'); e['id']='hall-floor'; h['hall-floor']=e
e['text']="The tunnel and hall east of door _4w8 are floor with natural cave walls now (wall-127), open at the door, and no room any more: compose lays a room's own floor over the water, which would hide the pond that fills most of the hall. It is a cave hall on natural ground. The brief asks for it in interiors; this is meant. The game map leaves out all of this. The five islands and the two spits in the pond are low mounds with jars and chests that people can stand on. The parts svgq.py reach calls islands here are cut off by light shore lines only."
h['ponds']={"id":"ponds","for":dr,"applies_to":{"box":[585,895,1560,1500]},"text":"The remark ticket-2026-12-31 is done: the deep water is cut out of the floor, for the decorator to fill with rm-f-pond: the big chamber L-8, the way to 176/5, the hall H-11 and the foot of the six drops F-8, G-8, H-8, F-9, G-9, H-9. By the same rule (W-12) three more: the foot of the seventh drop at E-10 (622,1300), the pebble ground in the south-west chamber at E-11, and a pond of about 50 square yalms west of the big one at (1410,941). Light shore lines (data-landing) mark where people wade in; they shut no way. Each of the four puddles of about 23 square yalms and less stays floor. This replaces what older handoffs say of wet ground that is not to be drawn."}
h['pond-outlines']={"id":"pond-outlines","for":["decorator"],"applies_to":{"box":[585,895,1560,1500]},"text":"The outlines of the ponds that touch a cave wall, which are no closed holes in the floor; the other eight are closed holes in floor-1. Islands stay out of the fill (evenodd). "+' '.join(f"{n}: {' '.join(q(r) for r in [P[k][0]]+P[k][1])}." for k,n in (('L-8','Big chamber L-8'),('way','Way to 176/5'),('H-11','Hall H-11'),('E-11','South-west pool E-11')))}
h['chamber-banks']={"id":"chamber-banks","for":dr,"meant":True,"applies_to":{"box":[1440,930,1560,1135]},"text":"The narrow banks between the big pond and the cave wall, in the south and east of the big chamber and on both sides of the way to 176/5, are floor in the data. They are cut off only by light shore lines: people wade to them."}
json.dump(list(h.values()),open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
new="""# Cartographer's report, map 176/4

## Second regeneration run of 2026-12-31, round r0
- Remark ticket-2026-12-31, done: the deep water is cut out of the floor in the big chamber (L-8), the way to 176/5, the hall (H-11) and at the foot of the six drops (F-8 to H-9), with light shore lines where people wade in. The ledges at the drops have not moved.
- Three ponds more than the remark names, by W-12 and the brief's table of hollows: the foot of the seventh drop (E-10), the pebble ground in the south-west chamber (E-11), which is now one pond with the pool there, and one of about 50 square yalms west of the big pond (K-8). Puddles of 23 square yalms and less stay floor.
- The edge follows walkable.geojson. Where that also leaves out the rock slope under a ledge, the edge of the dark pebbles in the texture decides, and the slope stays floor. Corners are rounded a little.
- The mounds with jars in the hall and the three mossy ones in the big chamber stay floor, as islands. Two low pebble humps in each pond at the drops, 10 square yalms and less, are left out.
- The hall is no room any more but floor with cave walls, open at its door: a room's own floor would cover the water on the finished map.
- On the way to 176/5 the water runs on past the cut and fades with the way.
- Remark steps-ledges: done in the last run, unchanged.
- Unsure: whether the water of 176/5 meets this one at the cut (1527 to 1545, 1088), as I see only this map; whether the editors want the three extra ponds; the hall as floor, not room.
- svgq reach still says that the middle of the way to 176/5 has no floor: that is the water. Two drops of 1.1 yalm, 1.9 yalm long, stay without a line.

## First regeneration run of 2026-12-31, round r0
"""
a="# Cartographer's report, map 176/4\n\n## Regeneration run of 2026-12-31, round r0\n"; assert a in s
s=s.replace(a,new)
s=s.replace("# The run of 2026-12-27, rounds r0 to r2","# The run of 2026-12-27, rounds r0 to r2\n\nWhat this part says of the hall as a room, the wet bed, the pebble ground and the pool's shape no longer holds.")
open(p,'w').write(s)
