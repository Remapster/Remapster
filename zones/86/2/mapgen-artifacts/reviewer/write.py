import json
d={"format":"remapster-review-delta/1",
"summary":"The north-east hollow is a pond now, as the ticket asks, and the way over it to 86/3 stays open. The rim, the pillar and the three passages fit the data and read well. One low finding: a free-standing rock in the west chamber has no outline.",
"remarks":{"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"},
"coverage":{
"G-8":"The rim is closed and fits the floor; the two dark holes at the north end are rightly walled past (W-07). The pillar is closed with bare paper inside. The boulder at (922, 1040) has no outline: see the finding. The standing rock at (932, 1028) is only about 7 px across, under the size of W-08.",
"H-8":"The way from the chamber to the north-east is open and its walls join. The drops listed at (1046, 999), (1072 to 1083, 980) and (968, 1045) are low shelves within 10 px of the wall, so they need no line (W-05).",
"I-8":"Pond in the pond colour, in the shape of the gap in the floor data; the brief lists both its parts as deep water. West and east shores are light landing lines and no wall crosses the way. The north shore is a thin edge against a strip of floor. The way to 86/3 is open and fades out. The hole at (1120, 984) lies behind the wall and is rightly left out.",
"G-9":"The way to 86/1 is open at the width of the data and fades out. The drop listed at (947, 1130) is a low shelf within 10 px of the wall (W-05).",
"H-9":"The way to 86/7 is open at the width of the data and fades out. The drop listed at (1003, 1096) is a low shelf within 10 px of the wall (W-05)."},
"new":[{"role":"cartographer","cell":"G-8/c3","box":[916,1034,928,1046],"ids":["floor-1"],"severity":"low","category":"missing",
"title":"The free-standing boulder in the west chamber has no outline",
"text":"At about (922, 1040) a boulder stands on the floor, and the map shows plain floor there. The texture shows it about 12 px across. Its top is at 2.2 yalm, the ground east of it at -1.4 to -1.7, and the shoulder on its north and west side at 0.6 to 0.9, still more than 1 yalm below the top. In the 3D view it is a block of rock with floor round it, no low mound. W-08 on the dungeon page asks for a closed outline with bare paper inside from about 10 px across, also where the game map leaves the rock out. Right is one small closed natural wall line round it, with the floor-1 floor taken out inside and the way open on both sides. It is close to the size limit: if only the upper block of about 8 px counts, leaving it out is fine."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of 86/2, Everbloom Hollow (regeneration ticket of 2026-12-31)

All five drawn cells looked at. One new finding, low: the boulder at (922, 1040) in G-8 has no outline. Reach, doors, lint, labels and leaders are clean.

## The ticket

Followed. The brief's table Hollows with water lists both parts of the north-east hollow, each as deep, so the condition in ticket-2026-12-31 holds. The hollow has the pond colour, its floor is cut out, and no wall crosses the way to 86/3.

## Routes

- 86/1 to 86/7, by G-9 and H-9: open all the way, south of the pillar. Nothing raised.
- 86/1 to the north end of the west chamber, by G-9 and G-8: open; it ends at a closed wall, as on the game map. Raised the boulder on the way.
- 86/7 to 86/3, by H-9, H-8 and I-8: open. The last part leads through the pond, from wall to wall; its light shores read as a way through.

## Unsure of

- **The pond.** The 3D view and the game map show bare ground; the water rests on the floor data alone (W-12). Only a look in the game settles it.
- **The boulder.** About 12 px across with its foot, about 8 px for the upper block alone, so it is close to the limit of W-08. The rock at (932, 1028) is about 7 px, and I raised nothing there.
- **The three passages.** The game map closes the rim at all three, and the surveyor found a rock slab in each. They are open because the brief lists doors (E-01). Whether they open in play was not checked.
- **Low shelves.** The drops check lists 7 without a line, the tallest 1.6 yalm. All lie along the foot of a wall, within 10 px, so I took them as shelves that need none (W-05).
""")
