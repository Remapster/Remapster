import json
necks=[884,576,908,591]
h=[{"id":"tower-necks","for":["cartographer"],"text":"The laid floor of each round tower runs on as a pale strip from the tower's door to the gap in the court wall (about 14 px). The gold tower ends at the door, so the strip shows as a light patch in all five courts. Court floor there (rm-f-floor_field) would make it go away. The box is the one at Rabbitear; Wolfsnout, Falconeye, Spiderleg and Tigermaw have the same.","applies_to":{"box":necks}},
{"id":"spiritwell-leader","for":["reviewer"],"text":"The leader of The Spiritwell runs from the place the game map prints the name to the tower, as on the game map. On that way it crosses the outer wall, two dashed ramp edges and the two sides of the tunnel from Rabbitear to Falconeye, which the game map does not show. All are crossed, none is followed. Every place outside the centre crosses its wall and court lines too.","applies_to":{"box":[696,746,1030,1030]}},
{"id":"spiritwell-shape","for":["reviewer"],"text":"The foot of the Spiritwell is the uneven five-sided line the game map draws, with the gold circle in it. In the data the foot is a ring of about the same size (radius about 32 px).","applies_to":{"box":[992,988,1060,1060]}},
{"id":"round-platforms","for":["reviewer"],"text":"The low round stone platforms with a dark disc in the courts and the centre are left out: the game map does not draw them and people walk over them. No water shows on this map, the ways up are ramps without steps, so there are no stairs.","applies_to":{"box":[974,870,1078,920]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 96/2 Fort Karugo-Narugo [S], round r0

There were no remarks and no findings.

**Drawn, all gold as on the game map**
- The five round towers, each as two overlapping circles. The outer circle is 2 px wider and 2 px farther out than on the game map, to cover the tower's floor.
- The Spiritwell: a gold circle in its five-sided foot.
- The four stone vaults over shut gates, on the drawing's own boxes.
- The seven turrets in the rock, their inner side laid on the terrace wall.

**Names**: Fivespires, Rabbitear, Spiderleg, Tigermaw, Wolfsnout, Falconeye and The Spiritwell, where the game map prints them. The two waves round Fivespires are left out as ornament.

**Not there**: water, stairs, trees, exits to other zones.

**Unsure of**
- The leader of The Spiritwell crosses five lines, more than N-11 allows. It follows the game map; two of the lines are a tunnel the game map leaves out.
- The foot of the Spiritwell is five-sided on the game map, but a ring in the data.
- The round stone platforms in the courts are left out. They could be added if the editors want them.
- A pale strip of tower floor shows in front of each tower door. It is the cartographer's, see the handoff.
''')
