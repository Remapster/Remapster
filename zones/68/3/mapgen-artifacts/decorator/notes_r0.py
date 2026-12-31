import json
p='out/handoff.json'; h=json.load(open(p)); b={e['id']:e for e in h}
b['one-label-three-exits']['text']="The three ways to Wajaom Woodlands share one label, as on the game map, though they are a little over the 160 px of E-05 apart (the road ends are about 190 and 295 px apart). Remark exit-arrows-along-roads keeps the shared name where it is. exit.zone_line:z1wc and exit.zone_line:z1wi therefore have an arrow and an empty text on purpose; the text is on exit.zone_line:z1wg."
b['one-label-three-exits']['applies_to']['box']=[920,780,1450,1010]
b['exit-arrow-directions']['text']="Remark exit-arrows-along-roads: each exit arrow starts about 4 px past the new end of its road and goes straight on: z1wc east, z1wi west, z1wg east, z1wo (Halvung) north with its name above. The three Wajaom Woodlands arrows do not point at the shared name, on purpose. Those of z1wc and z1wi are short, to end about 10 px before the caves; that of z1wo is short, so that the name fits under the grid line at y 704."
b['exit-arrow-directions']['applies_to']['box']=[590,700,1320,1010]
b['one-way-drops']['text']="Four red arrows, at the ledges that run the full width: (1055,1117), (1378,1056), (927,668), (1049,739). The heights and stops.geojson show a drop of about 2 to 3.5 yalms at each. That people cannot get up again comes from the height and a simulated walker, not from the game. The two half-width ledges and the banks by the shrine have a way past and so no arrow. The three in the tunnels are smaller (L-06), 0.6 to 0.65 of the full size; the one in the round hall has the full size."
h.append({"id":"pale-patch-round-chamber","for":["surveyor","reviewer"],"text":"The finished map has a pale, square-edged patch in the north round chamber, about (944,864) to (983,900). It is in neither the drawing nor the decor: compose lightens the floor there. The likely cause is the height map, which has no height in the middle of the chamber and three bits of roots at about 5 yalms beside it. The ground is level (h about -8.5), so the chamber should be one plain tone.","applies_to":{"box":[924,860,996,932]}})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 68/3, round r0 (regeneration ticket)

## Remark
- exit-arrows-along-roads, done. Each exit arrow starts just past the new end of its road and goes straight on:
  - G-6: from (926,798) to the right, to x 974, before the round cave.
  - G-8: from (938,991) to the left, to x 902, before the cave.
  - J-8: from (1242,992) to the right, to x 1302.
  - Halvung: from (673,802) up, with the name above the arrow.
  - The shared name Wajaom Woodlands has not moved.

## Unchanged
- The pond, the shrine tower with its stairs, and the four red one-way arrows. They were checked in the preview against the new drawing. The new upper ledges on the banks by the shrine touch none of them and get no red arrow, as people can walk up at one end.
- The game map prints no other names and draws no landmarks.

## Unsure
- A pale patch with square edges shows in the round chamber at G-7. It comes from compose, probably from gaps and roots in the height map, not from the decor. See the handoff.
- That the four ledges work one way only comes from their height and a simulated walker, not from the game.
- The shared name is far from the arrow at G-8, which points away from it, as on the game map.
- The flat back of the tower is the edge of the data.
''')
