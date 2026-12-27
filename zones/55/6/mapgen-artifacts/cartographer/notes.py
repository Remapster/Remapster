import json
A=["decorator","reviewer"]
h=[
("rocks-are-land",A,"Six boulders are drawn as closed outlines with paper inside, not floor: they are land, not water and not holes. The data counts their tops as walkable, but from the side they are steep and the game map draws most of them as shapes. The one at the south joins the big rock in the middle of the south part.",[808,1022,1236,1150]),
("scaffold-way",A,"The way between the two rocks at the broken scaffold is open on purpose: people walk under it. The scaffold itself is not drawn; it could be a small decoration.",[1000,1100,1036,1118]),
("terrace",A,"The high cave at H-7 opens on a terrace about 16 yalms up, some 8 yalms and more above the beach on both sides. Its ledge is closed: nobody walks from the terrace to the beach.",[898,905,960,948]),
("west-caves",A,"The caves west of the door at (704, 992) are drawn although the game map leaves them out: they are real floor that players reach. Whether they belong on this map is a question of the cut.",[543,900,708,1044]),
("shore-south",A,"The small beach at the south-west edge is floor of this map's data that is reached only from map 55/2. The coast line joins it to the shore north of it, as on the game map.",[755,1108,820,1186]),
("wreck",A,"The wreck is floor, open at the plank in the north and at the stern, where it leads to map 55/2. The inner lines are the sides of the raised stern deck. Stairs seen: two flights up to the bow deck near (996, 1352) and (1008, 1360), one up to the stern deck near (977, 1374). The cabin under the stern deck is left out: it lies behind a closed door, under floor that people walk on.",[935,1316,1036,1440]),
("water-cuts",A,"The brief lists ways at a height of -0.9 yalm, such as (823, 1152), (896, 1207), (928, 1344), (1152, 1091) and (1204, 1088). They are the sea bed where the data was cut, not ways on foot, so the shore stays closed there. The way at (956, 1380) is driftwood beside the wreck.",[810,1060,1216,1400]),
("bridges",["decorator"],"Plank bridges, drawn as strips of laid floor: at (929, 1087), (1120, 1076), (1085, 1123), (1155, 1118) and (1014, 1325). Water lies on both sides, except the rock east of the one at (1120, 1076).",[920,1060,1202,1336]),
("coast-east",A,"The line that runs east from the boulder is the coast of the next map, shown because the game map draws it. It ends in the open on purpose.",[1228,1036,1286,1066])]
json.dump([dict(id=i,**{"for":f},text=t,applies_to={"box":b}) for i,f,t,b in h],open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Report, map 55/6, round r0

There were no remarks and no findings. This is the first drawing.

## Drawn
- The floor and walls follow the walkable floor of the data, simplified. I took off driftwood and wreckage at the shore. All ground is natural but the plank bridges and the wreck, which are laid floor with straight walls.
- Ledges: the high terrace at H-7, the drop inside each of three caves, the rock before the wreck, the sides of the stern deck.
- Passages: the five cave doors, the plank bridge to 55/5, the wreck's stern and the small south-west beach to 55/2.

## On purpose
- Six boulders are outlines, not floor, though the data counts their tops as walkable.
- The caves west of (704, 992) are drawn; the game map leaves them out.
- The shore stays closed at the ways the brief lists at -0.9 yalm: that is the sea bed at the cut.
- The cabin under the stern deck is left out.

## Unsure
- Whether people can climb the boulders, above all the southern one at the scaffold.
- Whether the west caves belong on this map.
- The coast line in the east lies beyond this map's data; I placed it from the game map and a view of the zone.
""")
