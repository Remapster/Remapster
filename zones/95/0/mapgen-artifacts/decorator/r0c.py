import json
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id'].endswith('z2n2'): l['arrow'].update(gap=39,length=38)
    if l['id'].endswith('z2n0'): l['arrow'].update(gap=42,length=68)
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
h=[
{"id":"outpost-name-gone","for":["reviewer"],"text":"The label Outpost and its leader are gone: the outpost does not stand here and this game map does not print the name (rows 2, 25 and 29 of the table). The stone tower in its place has a small square for its top, and no name, as no file here names it.","applies_to":{"box":[980,440,1120,830]}},
{"id":"yagudo-towers-drawn","for":["reviewer","cartographer"],"text":"The game map does not draw the Yagudo towers. Four stand on the floor and help to see why the ways are closed, so each has a small plain circle (rows 6, 7, 8, 15 and 20). That in K-7 stands about 4 px and that in J-4 about 2 px off its true place, to stay clear of the wall line.","applies_to":{"box":[730,466,1408,940]}},
{"id":"no-tower-in-f7","for":["cartographer","reviewer"],"text":"At (745, 898) the 3D view shows a thick palm, not a Yagudo tower, so nothing is drawn there. The nearest tower stands on the rock at about (744, 930), out of reach.","applies_to":{"box":[738,890,752,906]}},
{"id":"horutoto-symbols","for":["reviewer"],"text":"The three Horutoto towers keep the landmark of the original beside their solid outline. The one in the east moved up 2 px, because its outline is wider here. Their exits, names and arrows are gone.","applies_to":{"box":[1200,974,1232,1040]}},
{"id":"small-changes-left-out","for":["reviewer"],"text":"New and gone ground without a drawing of its own: the craters and low barricades (rows 2, 3, 9, 10, 12 to 14, 16, 17, 19, 21 to 30) are walked through or too small, and the game map does not draw them. Row 11 is a Yagudo tower on the rock at (695, 717), out of reach. Row 18 is a tree. Rows 31 and 32 name no object and show nothing to draw. The road is drawn whole across the craters.","applies_to":{"box":[660,520,1348,1376]}},
{"id":"fort-way-no-stairs","for":["reviewer"],"text":"The way to Fort Karugo-Narugo [S] is level in the height map and has no treads in the texture, so it has no stairs. The game map does not draw this way.","applies_to":{"box":[1088,500,1136,604]}}]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report, West Sarutabaruta [S], round r0

No remarks and no findings were open. The decor and the names are the original's except for this:

- **Outpost**: name and leader taken out. The outpost is gone and this game map does not print the name. The stone tower in its place has a small square for its top.
- **Exits**: only Fort Karugo-Narugo [S] and Windurst Waters [S] are left. Both names stand between two grid lines, clear of the walls, and their arrows start where the drawn way ends. Windurst Waters [S] has two lines.
- **Yagudo towers**: four small circles on the floor, in F-6, F-7, J-4 and K-7.
- **East Horutoto Tower**: the landmark moved up 2 px, off the wider outline.
- The groups of the closed exits are gone. Water, hills, palms, road and the other names are unchanged.

## Unsure

- The game map does not draw the Yagudo towers. They can go if the editors want only what it draws.
- The Horutoto towers show twice, as an outline seen from above and as the landmark of the original beside it. This was so on the original.
- The cartographer's note names a Yagudo tower at (745, 898). The 3D view shows a palm there.
- The craters are not drawn, and the road runs on across them.
""")
