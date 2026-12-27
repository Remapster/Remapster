import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and complete: the hall, the loop, the terrace and the south tunnel follow the data, and all three ways out are open. Nothing keeps a player from finding the way. One blemish: the shadow under the terrace ledge is there only at its east end."
d['coverage'].update({
"H-7":"walls follow the rock, east boulder clear of the wall; the drop arrow's head lies on the lower way with room around it; the 1.2 yalm drop listed at (1026, 836) is the side of a boulder",
"I-7":"lower chamber as in the data; the drops listed at (1122, 906) and (1126, 900) are the foot of a rock bulge at the wall, no ledge needed",
"H-8":"ledge meets both walls, dashed foot of the rock matches the lower floor's edge in the data; the ledge's shadow is missing in the west (finding). Arrow crosses the edge from the terrace down; drops listed near (1050, 1028), (1054, 1038) and (1074, 1074) are rock at the wall's foot",
"I-8":"the climbing way is open from the lower way round to the terrace, both walls on the data's edge; the inner rock rightly has no hole mark",
"H-9":"side bay and narrow tunnel as in the data and on the game map; no wall at the zone line",
"I-9":"only the bottom of the climbing way's bend, its wall whole",
"H-10":"tunnel follows the data round the bend to the east, past where the game map stops; both walls whole",
"I-10":"the way runs on past the cut at u 1088 and fades, open at its end",
"H-11":"south wall of the bend on the data's edge, nothing else here",
"I-11":"exit arrow starts just past the end of the drawn way and points to the name; tip and name clear of lines"})
d['new']=[{"role":"compose","cell":"H-8/b1","box":[990,936,1040,972],"ids":["drops","ledge-tc8159"],"severity":"low","category":"design",
"title":"The terrace ledge has no shadow along its western half",
"text":"H-06 asks for a soft shadow along the foot of every drop. Under ledge-tc8159 it shows only at the east end, from about x 1030 to 1056. From the west wall at (992, 970) to about x 1027 the floor below the line keeps the plain colour, and the mask rm-drops is 0 there. The drop is just as high in the west: 21.7 yalm above and 9.8 below at x 1000, 21.3 and 9.1 at x 1010, 21.5 and 8.8 at x 1018. Right would be the same shadow on the lower ground, north of the line, from wall to wall. Also in: H-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, review r0 of map 174/1 (Kuftal Tunnel)

The map can go on: one finding, low, for compose. The shadow under the terrace ledge is missing in its western half.

What I am unsure of, for the editors:

- **The red arrow on the terrace (`drop.terrace`).** The data shows a drop of about 12 yalm, and walkable floor up to the edge. In 3D a rope fence runs along the whole edge. Whether it stops people cannot be told from the files. If it does, the arrow should go. Somebody should try it in the game.
- **One tone for all heights.** The floor climbs from about 9 to 42 yalm, and the terrace lies about 12 yalm over the lower way, but all of it has the same colour. mapgen spreads its tones over at least 120 yalm, so I took this as meant and raised nothing. The ledge and the arrow alone show which side is high. `mg tone` could set a nearer highest point.
- **The end of the south tunnel.** The map follows the data round the bend to the east. The game map stops earlier and points straight south. I judged the data's shape right (M-03), with the arrow and the name moved to fit.
- **The boulders.** They are not on the game map. They are in the data, do not close the hall as drawn, and help people find their way, so I left them.
""")
