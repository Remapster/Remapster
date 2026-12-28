import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"J-9":"unchanged, corridor opens into the southeast chamber","I-10":"unchanged, treads clean","J-10":"unchanged, southeast chamber closed and round"})
d['summary']="All four findings of the zone review are fixed: the floor has its name, the pillar has its bowed sides, the tower's outline is centred on the hall, and the ring on the warp pad is gone. Every way is open and the walls join. Nothing new to raise."
d['changes']=[
{"id":"F003","status":"fixed","why":"Ninth Floor stands at (1024, 417), type place, without the tildes, where the game map prints it, and it is clear of every line."},
{"id":"F004","status":"fixed","why":"wall-5 has four gently bowed sides with corners at (974, 974) to (1074, 1074), along the floor's edge in the height map and the texture, and the floor meets it all round. The outline of 157/8 is not in this folder, so I compared it with this map's data and the finding's words only."},
{"id":"F005","status":"fixed","why":"The outline now runs from 492 to 1556 px both ways, so its middle is (1024, 1024), that of the hall. Its shape is unchanged."},
{"id":"F006","status":"fixed","why":"The ring is gone; the platform's outline, the treads and the side rails stay."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, 157/9

All four findings of the zone review are fixed, and there is nothing new. The checks are clean; the two loose ends lint lists are the side rails of the warp pad, and meant.

I should have raised the missing name Ninth Floor (F003) myself: I took it for a part of the title that mapgen adds. It is a label.

Unsure of:

- The pillar (F004) follows this map's data. Whether it is the same line as wall-t01488 of 157/8 can only be seen with both maps side by side; that one is not in my folder.
- The outline of the tower (F005) and the plain warp pad (F006) are right here; that they match the other floors I take from the findings.
- The middles of the spiral stairs are plain, as on the game map. The rim is 1.6 yalm high beside the chamber floor, but only about 1 yalm along the southeast flight, right at the climb. If players can step over it there, the fill of a hole (W-11) would be right.
- The pool is drawn as water because the data flags it and the game map fills it grey-green. In 3D only a dark bottom shows.
""")
