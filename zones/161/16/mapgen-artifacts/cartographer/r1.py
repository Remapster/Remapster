import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='ramp-ends':
        e['text']="Eight ledges end in the open on purpose, two at each climb: one ends at its foot, the other at its top, where the landing is open to the quarter. Correction to round r0: the four climbs are flights of stairs, not smooth ramps; the 3D view shows the steps. The drawing leaves plain floor there; the stairs are the decorator's. In px: north x 992 to 1004, y 928 to 941; east x 1044 to 1056, y 992 to 1004; south x 980 to 992, y 1044 to 1056; west x 928 to 941, y 980 to 992."
json.dump(h,open(p,'w'),indent=1)
ids=["floor-1","wall-1","wall-2","wall-3"]+["ledge-%d"%i for i in range(1,9)]
json.dump([{"id":"F001","reply":"fixed","text":"floor-1 is now laid floor (rm-f-floor_built) and the three walls and eight ledges are built (rm-s-wall_built), all at the same positions. The 3D view shows the gold pattern along the foot of the wall and cut steps, and the game map draws the hall straight. I cannot see 161/1, 161/2 and 161/15 from this sandbox, so the match with them rests on the finding.","changed":ids}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Castle Zvahl Baileys, map 161/16, round r1

- F001, fixed: the floor is laid floor and all walls and ledges are built, straight lines. No position changed.
- Corrected in the handoff: the four climbs are stairs, not smooth ramps as round r0 said. The drawing keeps plain floor there, for the decorator's stairs.

As in round r0:

- Drawn by hand from the height map, checked against the game map: one floor, the closed outer wall, the edges of the four quarters, the drop beside each flight of stairs, and the X of ribs in the middle.
- The quarter edges are slightly uneven in the data, about 1 px; they are drawn straight, as on the game map.
- Left out on purpose: the lines of the teleporter pads, the thin columns, the bulges on the outer wall and the level 1 pieces (no bridge).
- `svgq.py finish` names eight open ledge ends (at the stairs) and small drops at the pads. Both are meant.

Unsure:

- The open ledge ends are now cut square in the preview, where the natural lines ran to a point (W-10). compose decides that; nothing in the drawing sets it.
- The pads reach 1.2 yalm at their steepest places, a little over the climb of 1.0, and have no line, as on the game map.
''')
