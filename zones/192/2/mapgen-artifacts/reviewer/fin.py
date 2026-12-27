import json
p='out/review-delta.json'; d=json.load(open(p))
c=d['coverage']
c["D-12"]="round chamber and its corridor match the data, door _5c6 is open, the dome reads as a solid landmark; the listed drops there are the dome and low steps; clean"
c["E-11"]="hall corner and machine clean; the corridor ends at 614,1440 at a real stone wall (seen in 3D), so its closed end is right"
d["summary"]="The map follows the data and the game map closely: every way is open, the three passages run on, and the parts the game map leaves out fit in well. One fault needs work: the dwelling in G-8 has a gallery about 4 yalms over its floor, and its edge has no line. The subtitle is a question for the editors."
d["new"]=[
{"role":"cartographer","cell":"G-8/a3","box":[838,1042,866,1067],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"The gallery in the dwelling has no ledge",
"text":"Behind door _5ca a rock gallery runs round a sunken floor. The height map gives about 4 yalm on the gallery and 0 on the floor, both are walkable in the data, and mg view shows a sheer rock face between them, with stone steps up in the north-west. The map draws one flat floor, so the steps (stairs.dwelling) lead nowhere and a player cannot see the drop (W-05). These are not furniture or hangings. Right would be one natural ledge along the inner edge of the gallery, open at the steps. The 2.5 yalm contour gives about: from the east side of the steps (848,1045) by (858,1045) and (861,1047) to (863,1052); then from (862,1060) by (859,1066), (848,1066) and (844,1064) to (841,1058) and (842,1051), the west side of the steps. Keep the way in from the door open between (863,1052) and (862,1060): people walk through there at floor height, though the height map shows a narrow strip of rock at 4.5 yalm over it. The outer rock wall and the door stay as they are."},
{"role":"compose","cell":"H-2/c1","box":[960,194,1088,236],"ids":[],"severity":"low","category":"missing",
"title":"The game map's subtitle Beetle's Burrow is not on the map",
"text":"The game map prints ~Beetle's Burrow~ under its title. The finished map has Map #2 in that place, and the name is nowhere else on it. It is the only name the game map gives this part of the ruins. For the editors to decide: should the subtitle show it, in place of the number or beside it?"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 192/2

All 24 cells looked at. The map is close to the data and the game map; one finding sends it back.

- **Dwelling, G-8 (medium, cartographer):** the gallery about 4 yalms over the floor has no ledge.
- **Subtitle (low, compose):** the game map says ~Beetle's Burrow~, the finished map says Map #2. The editors decide.

## Unsure

- Over the way into the dwelling, about (862 to 864, 1052 to 1060), the height map shows a narrow strip of rock at 4.5 yalm. I could not tell whether people can walk across it on the gallery. The finding asks to keep the way below open and draw no line there.
- Doors _5c3, _5c4 and _5c7 are drawn as wide as their corridor, though the doors are 2 to 3 yalm narrower. A jamb would show less than 1 px past the wall line, so I took the cartographer's reason and raised nothing.
- The caves in the west lie about 8 yalm under the rest and have the same tone. That follows from the smallest height range mapgen uses, so I raised nothing.

## Checks

reach, labels, leaders and decor-check are fine. The four loose ends lint names are the openings for the steps of two machines in the hall. Besides the dwelling, the drops listed are rims of rock walls, the sides of the machines' steps, and the dome with its low steps.
""")
