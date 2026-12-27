import json
rocks=['rock-pillar-north','rock-pillar-west','rock-pillar-mid','rock-pillar-east','rock-low-north','rock-low-south']
json.dump([{"id":"F001","reply":"fixed","text":"Each of the six outlines in the great hall now has a flat rm-f-rock shape inside it, kept within the wall line. The outlines are unchanged.","changed":rocks}],open('out/replies.json','w'),indent=1)
json.dump([
{"id":"statues","for":["reviewer"],"text":"The game map draws neither statue. Both are added as small landmarks, a ring with paper inside and a dot: one on the rock platform just inside the middle west arch, one in the small room south of the hall. People walk round them. The platform itself has no outline, since a line there would read as a wall across the way in.","applies_to":{"box":[908,1036,1074,1138]}},
{"id":"ways-on-unnamed","for":["reviewer"],"text":"The three passages at (896,864), (1280,992) and (1152,1312) have no label on purpose: the game map prints none, and E-04 says that nothing on a map tells which map a passage leads to.","applies_to":{"box":[860,840,1316,1330]}},
{"id":"east-stairs","for":["reviewer"],"text":"The game map draws no stairs in the east corridor. The height map and the 3D view show one flight from x 1220 to 1272, so it has thin stair lines (F-08), 5 px apart and so fewer than the real steps.","applies_to":{"box":[1218,984,1274,1000]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Castle Oztroja, map 151/1, round r0

This round brings the decor and the label to the style guide of today.

- F001, fixed: the six rocks in the great hall have a flat rock colour inside their outlines, so they no longer read as rings or pits.
- Stairs: the flight in the east corridor is new, 11 thin lines across the climb from x 1222 to 1272 (F-08).
- Landmarks: the two statues, at (930, 1056) and (1056, 1124), now have the landmark outline and paper inside (L-01). The game map draws neither.
- Label: Meriphataud Mountains, the only name the game map prints beside the title, stays where it is printed. Its arrow now starts where the drawn way has faded out (E-05).
- Water: none in the data and none on the game map.
- Holes and pits: none on this map. The trap door at (1184, 1046) is plain floor (R-07).
- Left out: the thin fire stands, the lamps and the patches of grass in the hall. They are small, and the game map has none.

Unsure of:
- The statues have no name in any file here, so they have no label.
- The statue in the hall stands in the middle of the way in. With its ring it takes up most of the width between the two rock bumps, though people can walk round it.
""")
