import json
p='out/handoff.json'
d=json.load(open(p))
d.insert(0,{"id":"west-gate-open","for":["decorator","reviewer","editor"],"applies_to":{"box":[668,976,740,1008]},
"text":"The raised middle way at the west gate stays open to 138/2, as west-gate-way-open asks: no line across it, its floor runs on to x 672. The original 161/1 differs at floor-9, wall-t26cf2 and wall-1; its changes there are left out here on purpose. The 3D view shows a grille in the gate (door _3u3), which the zone's data lists as a door. It opens by the remark and that list; nobody in this run saw it move. It could become a marker."})
d.append({"id":"low-floor-stairs","for":["editor","reviewer","decorator"],"applies_to":{"box":[775,839,825,1145]},
"text":"Question for an editor: can players walk down to the low floor (height 20) round the raised halls? stops.geojson has an unseen wall, both ways, across each of the two stairs, at (793, 859 to 869) and (793, 1112 to 1127), and reachable.geojson leaves out the low floor, about 2300 square yalms on each side. The 3D view shows plain stairs with nothing across, and the game map draws this floor like the rest. As only the data speaks against it (F-03), the drawing keeps it at full strength and the stairs open. If nobody gets down there, the two stairs need a closing line, and F-03 (paler lines) or E-11 (left out) decides the rest."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Cartographer, map 138/1, r0

A run for a regeneration ticket. No findings; one new remark. **The drawing did not have to change**: it already was as the remark asks.

## The remark
- west-gate-way-open: checked in the drawing, in the finished map's preview and with the checks. The middle way (y 985 to 999) is open, no wall line crosses it at x 726 to 732, and its floor runs on west to x 672. Door _3u3 is reported open, the way to 138/2 drawn. The two low side ways end at the wall at x 732.

## Not taken over from the original
- floor-9, wall-t26cf2 and wall-1 (F-8): the original's changes at its west gate. They are left out, as the remark says the gate opens here.

## Left as it was
- Place 1: the tunnel's new piece to x 1491 is not drawn. The way past the exit already runs beyond where the game map ends it.
- Places 4 to 17: small things in the halls, no wall or floor. The four drops the check still lists are at crate stacks.
- What the checks report as loose ends, islands and narrow doors is in the approved original too.

## Unsure
- For an editor: whether players can get down to the low floor round the raised halls. The data has an unseen wall across both stairs (x 793, y 859 to 869 and 1112 to 1127) and calls that floor out of reach. The 3D view shows open stairs and the game map draws the floor as any other. It stays open and at full strength; see low-floor-stairs in the handoff. The last run did not mention this.
- The 3D view shows a grille in the west gate. That it opens rests on the remark and on the door in the data.
- Whether the way to Xarcabard [S] should show its full length to x 1491.
- The markers map_a and map_b lie west of the closed side ways, off this map's floor.
""")
