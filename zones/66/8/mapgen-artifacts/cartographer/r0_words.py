import json
h = json.load(open('out/handoff.json'))
by = {e['id']: e for e in h}
by['log-bridges']['text'] = ("Each hall has eight log bridges, two at each corner, from the raised corner to the terrace along the wall. Each is a small laid floor of about 13 by 5 px. A short straight line (ledge-134 to ledge-165) closes its edge towards the hall and joins the two ledges beside it, as people drop about 4 yalm there (F009). The way along the bridge is open at both ends, and the two sides of the gully run under it, faint.")
by['middle-terraces']['text'] = ("The terraces and corner steps of the middle hall end in drops of 4 to 8 yalm on every side. No way up to them was found in the data, so each is an island by its ledges. They keep their floor, as they are the same terraces with log bridges that people walk in the other three halls. The lines are kept at full strength, as they are the cliffs people see from the ground.")
by['jars']['text'] = ("The jar-shaped cell with the barred door _jup at (1156, 817) and the clay oven at (1289, 1154) are objects on the floor, not walls. The door has no line on purpose. The oven is not drawn, as F006 asked.")
by['crossing-drops']['text'] = ("At the crossings by (896, 896) and (1152, 896) a bank of about 3.6 yalm runs right across, with no ramp beside it (ledge-30, ledge-31). People drop from the hall side to the north side and do not climb back there. The game map shows neither. Each has its one-way arrow; the lines there did not move in this round, so F010 can be settled by the arrow's size and place alone.")
by['passages-covered']['text'] = ("The ways past all six passages have dashed sides, as on the other maps of the zone (F004). Each is a rock tunnel with a gate in it, and E-02 has dashed sides under a gate. data-covered is \"yes\" on all six by hand: the brief's list of doors has only three of these gates, so compose would leave the others solid.")
h.append({"id": "mound", "for": ["decorator", "reviewer"], "applies_to": {"box": [998, 998, 1045, 1046]},
  "text": "The mound in the middle hall is a rock of about 19 yalm with sheer sides, which nobody gets onto. It has no floor inside its outline ledge-27 on purpose, only bare paper (F-05, F011). It is no hole and no pit. The lines inside are its steps."})
json.dump(h, open('out/handoff.json', 'w'), indent=1, ensure_ascii=False)
new = [f'ledge-{i}' for i in range(134, 166)]
json.dump([
 {"id": "F009", "reply": "fixed", "changed": new, "text": "Each of the 32 bridges has one solid line along its edge towards the hall, from the end of one ledge to the end of the other. It is straight (rm-s-wall_built), as it runs beside planks (W-01). The heights agree with you: at floor-8 the bridge lies about 4 yalm over the corner step. Both ends of the bridge and the faint lines under it are as they were. The handoff log-bridges is corrected. 66/4 is not in my folder, so I could not compare the line with the one at (944, 861)."},
 {"id": "F011", "reply": "fixed", "changed": ["floor-1"], "text": "The floor is left out inside ledge-27, which is the whole outer outline; ledge-28 lies inside it. Seen in 3D from the south, the north-west and the east, the sides are sheer. The lines did not change. The terraces of the middle hall keep their floor: see the handoff middle-terraces."},
 {"id": "F004", "reply": "fixed", "changed": ["floor-3", "floor-6", "floor-7"], "text": "data-covered is \"yes\" again on floor-3, floor-6 and floor-7, so all six ways are dashed in the preview. In 3D the gates at (1088, 738), (1182, 1280) and (1280, 1122) are the same wooden gate in a rock tunnel as the one at (832, 862). My message did not list this finding, but it is open and about my file. I do not know what set the three to \"no\" after the last run."},
], open('out/replies.json', 'w'), indent=1, ensure_ascii=False)
open('out/report.md', 'w').write('''# Mamool Ja Training Grounds, map 66/8: cartographer, round r0 of the run for the ticket

## This round
- Ticket, fault 2, and F009: each of the 32 log bridges has a solid, straight line along its edge towards the hall, which joins the two ledges beside it. The ways along the bridges stay open.
- F011: the mound in the middle hall has no floor inside its outline any more.
- F004: the ways to 66/3 and to 66/9 (north and south-east) have dashed sides again, like the other three. This finding was open, though the message for this round did not list it.
- Ticket, faults 1 and 3 (the tree and the arrows), are the decorator's. No line near them moved.
- Nothing else in the drawing changed.

## Left out on purpose, as before
- High ledges in the bays of the hall walls, about 7.5 yalm over the terrace, which nobody reaches: the wall runs along their foot.
- The narrow ledges over the tunnel mouths, and the jar-shaped cell and the clay oven, which are objects.
- The narrow shelves at the foot of some chamber walls, about 3 to 5 px wide, such as at (1140, 1228).

## Unsure
- Whether the bridge lines match 66/4 in every detail: that map is not in this folder. They follow the words of the ticket and of F009.
- Whether people can get up on the terraces of the middle hall. The heights show no ramp there. They keep their floor, as they are the same terraces that people walk in the other halls; by F-05 taken strictly, they would be bare paper like the mound.
- Whether the banks across the two side crossings are one-way in play. The heights show no way up beside them.
- What set the three ways past the passages back to solid after the last run. If a program did it, it may do so again.
''')
