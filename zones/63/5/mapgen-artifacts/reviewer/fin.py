import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['I-11']='end cave closed and joined, the same end shape as the others; clean'
d['summary']='The cavern is right and easy to follow: every tunnel, bridge and passage is open, the walls join, and the cleft reads as pits with the sloping path and two bridges between them. The one blemish is that the whole floor has a single tone, though the north tunnel lies about 20 yalm above the rest.'
d['new']=[{"role":"cartographer","cell":"H-6/b3","box":[871,599,1064,850],"ids":["floor-1"],"severity":"low","category":"design",
"title":"the high north tunnel has the same tone as the caves 20 yalm below",
"text":"The north tunnel and its chamber lie at about 60 yalm, the main floor at about 40, the path between the pits falls from one to the other. On the finished map all of it has the same colour (#eac883 at (992, 720) and at (1184, 672)), so nothing shows that the way climbs. H-01 wants higher floor lighter. `mg tone` shows why: the highest point is 100.21, far above any floor here, so 20 yalm hardly count. Right would be the north tunnel visibly lighter than the caves, with the path going from shade to shade (H-02). A highest point of about 70 (the least mg allows above the main floor) should do it; keep the main floor at 40.21. If the tone still does not change, say so in the reply. Also in: G-5, H-5, H-7, I-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of 63/5, Lebros Cavern

All 25 cells looked at. One finding, low.

Unsure of:

- **Tone by height.** The north tunnel is about 20 yalm above the other caves and has the same colour. The default heights of the tone cause it, and H-01 says a map with little height hardly changes, so I raised it as low only. I did not try the other setting.
- **The cleft.** The game map draws it as one plain passage, the map as four pits (W-12). Heights and texture agree with the pits: lava at 9 yalm, bridges and ledges at 36 and more. An editor may want to see it once, as it differs from the game map.
- **Lava pools.** They are left as plain floor in the four chambers and the hall. The game map draws none and the data has floor over them, so I raised nothing.
- **Short ledges on the cleft's walls** are left out. The surveyor could not prove that nobody gets there; in the pictures they look cut off.
- `svgq.py doors` says "wall through" at nine doors. Each is open on the map; the door's box is wider than the tunnel.
- `measure.py drops` lists the edges of the lava pools and small bumps at the tunnel walls as drops without a line. None is a drop in a way.
''')
