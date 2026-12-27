import json
h=[]
for i,b,f,s in [("block-west",[836,900,892,956],"ledge-te381f","north-east"),("block-middle",[964,900,1020,956],"ledge-td1695","south-west"),("block-east",[1156,964,1212,1020],"ledge-td8e96","north-west")]:
    h.append({"id":i,"for":["decorator","reviewer"],"meant":True,"applies_to":{"box":b},
    "text":f"Rock block about 6 yalm over the hall floor, closed ledge {f} all round as on the game map. The top is floor inside a closed line on purpose. The outline includes the low shoulder on the {s} corner (about 1.5 yalm over the floor); the step of about 1.6 yalm from there up to the top has no line of its own, as the game map draws none and the shoulder is only some 10 px wide. Nobody has tested whether players can climb up."})
for i,b in [("pool-west",[880,915,893,940]),("pool-middle",[963,916,977,943]),("pool-east",[1155,980,1169,1006])]:
    h.append({"id":i,"for":["decorator","reviewer"],"applies_to":{"box":b},
    "text":"The floor has a hole here for the small pool at the foot of the block; until water is drawn it shows bare paper. The hole follows the hollow in the height picture (below -19.95 yalm) and ends on the ledge. The data flags water here and the game map draws a darker shape, but no water shows in the texture. If it is judged dry, the hole in floor-1 must be closed."})
h+=[{"id":"stairs-north","for":["decorator"],"applies_to":{"box":[858,768,935,832]},"text":"Four flights, seen in the texture picture: x 858-870 from y 774 to 792 (treads run east-west); y 794-806 from x 870 to 890 and from x 903 to 920 (treads run north-south); x 921-935 from y 808 to 826 (treads run east-west). It climbs from the cave to the north end. The landings between are flat."},
{"id":"passage-north","for":["decorator","reviewer"],"applies_to":{"box":[858,736,870,768]},"text":"The passage to 200/1. The map's data ends at y 768; the floor beyond is the short way past it, 32 px, a little longer than on the game map."},
{"id":"tunnel-pillar","for":["decorator","reviewer"],"applies_to":{"box":[938,1050,956,1060]},"text":"wall-1 is a rock pillar from floor to ceiling, people pass on both sides. The game map leaves it out. It is rock, no hole or pit."},
{"id":"tunnel-spur","for":["reviewer"],"applies_to":{"box":[982,1040,996,1060]},"text":"The two walls meet in a thin rock spur, as on the game map; it has true width under 3 px, so it reads as one thick stroke."},
{"id":"inner-bank","for":["reviewer"],"text":"The traced lines just inside the hall walls (wall-t58b8f, wall-t23c4c, wall-t86bd8, wall-t8042e, wall-ta14ee, wall-t66f02, wall-t0f75d, wall-t7ec8d) are left out on purpose: they are steps of 1.1 to 1.4 yalm in the rock bank at the foot of the walls. The game map draws only the outer line."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 200/16, round r0

There was no feedback and no finding.

## Drawn
- The cave as natural floor with one outer wall line, taken from the traced lines and the walkable floor, and simplified.
- The stairway in the north as laid floor with straight walls. The gaps in its traced walls are closed. It is open at the passage to 200/1, with 32 px of way beyond.
- The rock between the two tunnels, the thin spur in the tunnel, and a rock pillar that the game map leaves out.
- A closed ledge round each of the three rock blocks, from the height picture.

## Left out on purpose
- The short traced lines inside the hall walls: low steps in the rock bank, 1.1 to 1.4 yalm. The game map has none of them.
- The step between the low shoulder of each block and its top, about 1.6 yalm.
- Loose stones and beams, and two small scraps of walkable floor behind the walls, at (974, 1003) and (1050, 1147).

## Unsure
- Whether players can climb the three blocks. They are drawn closed.
- Whether the three small pools are water. The floor has a hole for each, so the decorator has to fill them, or the holes must be closed.
- Whether the bank steps, which are just over the climb of 1 yalm, should have a line after all.
""")
