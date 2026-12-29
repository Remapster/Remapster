import json
same="E-6 F-6 D-7 E-7 F-7 H-7 D-8 H-8 G-9 H-9 F-10 H-10 I-10 E-11 F-11 I-11 J-11 K-11 K-13".split()
c={k:"nothing new drawn here, still clean" for k in same}
c.update({"E-7":"trunk-1 unchanged; floor now shows between it and trunk-2","E-8":"trunk-2 is short, the way north of it is open","F-8":"the way between trunk-4 and trunk-6 is open",
"G-8":"trunk-5 is short, a clear band of floor below trunk-3","E-9":"the way between trunk-12 and trunk-15 is open","F-9":"trunk-9 ends at the middle of the way, trunk-6 is short; both ways open",
"E-10":"trunk-15 is short, its foot still in the bite","G-10":"trunk-18 ends below the south pit, the root between the halves is free","G-11":"trunk-26 is short, the way below trunk-24 is open",
"H-11":"trunk-28 ends at the middle of the way, floor shows up to wall-23","J-12":"trunk-36 is short, the way is open","K-12":"trunk-34 is short, the way below trunk-32 is open","J-13":"trunk-37 is short, the way below trunk-35 is open"})
json.dump({"format":"remapster-review-delta/1","summary":"The map is ready from my side. The eleven trunks are shorter now and every narrow way shows a clear band of floor. Walls, floors, pits, tunnels and trees match the data and the game map.",
"remarks":{},"coverage":c,"new":[],"changes":[{"id":"F002","status":"fixed","why":"I looked at all eleven up close: the ten end at or before the middle of the way, with floor showing past the tip, and trunk-18 ends below the south pit. The feet are still in the bites."}]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r2, Escha - Zi'Tah (288/0)

F002 is fixed and there is no new finding. Nothing is open.

## What I am unsure of, for the editors

- **The bare trunks.** They are a plain shape made for this map, as there is no stencil for one. Eleven are 20 to 25 px high, the others about 38, so that the narrow ways stay open.
- **The spur at (1410, 1553).** The game map draws it, the data has no floor joining it to the way. It is left out.
- **The great tree in the east.** The game map does not draw it, and the west side of its outline is estimated.
- **The pits.** Whether they hold water in the game is not known. They are drawn as pits.
- **The drops.** `finish` still lists 2264 drops with no line beside walked floor. I judged them by the height maps, not one by one.
""")
