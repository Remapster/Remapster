import json
B=["decorator","reviewer"]
h=[
{"id":"behind-last-gate","for":B,"meant":True,"text":"The corridor behind the gate at x 1508 is floor nobody reaches: drawn with paler lines (F-03). That gate looks like the four doors before it, but it is no door in the data, no exit lies behind it and the walkable floor ends at it, so it is a wall line (E-01).","applies_to":{"box":[1500,860,1628,918]}},
{"id":"last-gate-open","for":["editor","reviewer"],"text":"Does the gate at x 1508, y 889 ever open in the game? The data has no door there, so it is drawn shut, and the corridor behind it is paler. If it opens, take out its line.","applies_to":{"box":[1500,860,1516,918]}},
{"id":"four-gates","for":B,"text":"Doors _510 to _513 stand across the corridor at x 940, 1060, 1183 and 1384. Each is as wide as the corridor, so nothing of them shows in the walls. That is meant.","applies_to":{"box":[930,860,1394,918]}},
{"id":"second-chamber-walls","for":B,"text":"The side walls are drawn at y 852 and 926, the foot of the sloping wall, where the walkable floor ends. The traced lines at y 822 and 956 are the end of the slab behind the wall. The brief lists the six strips between as floor nobody walks; they are the sloping foot of the wall with its lattice windows, and are left out on purpose. The four bumps are the pillars that stand against the walls.","applies_to":{"box":[1190,818,1378,960]}},
{"id":"slab-ends","for":B,"text":"The six pieces of floor the brief lists behind doors _510, _512 and _513 are slab behind solid wall with no way in. They are no rooms and are left out on purpose.","applies_to":{"box":[868,828,1398,950]}},
{"id":"straight-tunnel","for":B,"text":"The walls of the west tunnel swing in and out by about 1 yalm; they are drawn straight on purpose (W-07).","applies_to":{"box":[655,856,834,922]}},
{"id":"entrance-steps","for":["decorator"],"text":"Two low steps of about 0.45 yalm each lead up to the east across the whole first chamber, at about x 864 to 876 and x 884 to 896. No ledge is drawn, as people walk up them.","applies_to":{"box":[860,840,900,938]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# The Celestial Nexus (181/0), round r0

No remarks or findings were open.

## Drawn
- The west tunnel, the first chamber, the corridor, the second chamber with its four pillars, and the east corridor. All of it is laid stone with built walls.
- The way past the exit to The Shrine of Ru'Avitau is a short piece of 64 px, as there is no game map to say how far it goes.
- The corridor behind the last gate has paler lines, as nobody reaches it (F-03).

## Moved or left out on purpose
- Second chamber: the side walls stand at the foot of the sloping wall, not at the end of the slab behind it. The strips the brief lists there as floor nobody walks are left out.
- The six pieces of slab behind solid walls, which the brief lists as floor behind doors, are left out.
- The small swings of the west tunnel are straightened (W-07).
- The north and south halves are drawn as mirror images; the traced lines differ from that by about 1 px.

## Unsure of
- Whether the last gate (x 1508) ever opens. The data has no door there, so it is a wall line.
- Whether the sloping strips in the second chamber should be floor: the brief's table and the surveyor's note disagree. I followed the surveyor's note, as the walkable floor ends there too.
''')
