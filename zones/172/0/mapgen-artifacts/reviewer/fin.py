import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map reads well: every way, chamber, dead end and exit of the game map is at its true place, and the six new ledges close the canal banks off from the tunnel mouths, with the bridge and the water work open. In the great chamber three raised shelves nobody can get onto have no ledge and look like floor. The green pool in the southwest looks like a dry hollow in the data."
d['remarks']={"cartographer:canal-bank-ledges":"followed"}
d['new']=[
{"role":"cartographer","cell":"I-9/d2","box":[1047,1100,1194,1194],"ids":["floor-9","wall-t5669d","wall-t39eff","wall-ta40e0"],
"severity":"medium","category":"missing","title":"Three raised shelves in the great chamber have no ledge",
"text":"This answers the question in chamber-upper-steps: yes, the upper steps get a line. Along the west, east and south wall of the great chamber lies a shelf about 5 to 6 yalm deep at its widest. The ground in front is at about -6.6, the shelf at about -4.1 to -5.1, so the rise is 1.6 to 2.5 yalm with a sharp edge in the height map. The data has no way up to any of them (286, 265 and 263 yalm² out of reach). The map shows plain floor up to the outer wall. W-05 asks for a line at every drop of more than about 1 yalm, and F-05 for bare paper on raised ground nobody can get onto. Right would be one natural ledge along each edge, both ends on the chamber's outer wall, and no floor behind it. The edges run at about: west (1051,1112), (1056,1116), (1057,1125), (1058,1129), (1055,1134), (1051,1137); east (1188,1104), (1182,1109), (1181,1112), (1184,1117), (1185,1125), (1189,1129); south (1105,1189), (1110,1186), (1119,1185), (1126,1181), (1132,1183), (1137,1186), (1142,1188). Take the exact course from the height map. The outer wall stays. The lower steps in front, and the strips only 2 to 3 px wide beside the shelves, need no line. Also in: H-9."},
{"role":"cartographer","cell":"H-11/b4","box":[985,1428,1010,1452],"ids":["floor-9","wall-t60681","water.pool","water.pool-edge"],
"severity":"low","category":"wrong","title":"The green pool in the southwest looks like a dry hollow",
"text":"The hollow at the west end of the southwest tunnel is drawn as a pond, because the game map tints it green. The brief lists all water that shows from above, and it has only the canal. The ground falls here from about -8.7 to -13, people are stopped at the edge, and the 3D view shows bare rock at the bottom. W-12 (2026-12-29, newer than the drawing) says that a deep hollow with a dry bottom that nobody can walk in is a pit, also where the game map tints it like water. One doubt is left: the 3D view shows no water surface in the canal either, so it does not prove the hollow dry, and the decorator called the water data unsure here. The decorator has water.webp and can settle it. If there is no water in it, right would be: the cartographer closes the outline round the hollow with data-pit=\"1\", and the decorator takes water.pool and water.pool-edge out. If there is water, the pond stays as it is."}]
d['changes']=[{"id":"F001","status":"open","why":"Better, but not done. Looked at zoom 8 at both ends: the two outer walls now taper to y 512 and y 1152. The two lighter bank lines (wall-3 and wall-tc844c in the north, wall-t18253 and wall-5 in the south) still stop at full width with a round cap while the water between them fades. Only these four ends are left."}]
c=d['coverage']
c['H-11']="south stub of the closed way is joined to the tunnel; the green pool at the west end looks like a dry hollow in the data"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Zeruhn Mines (172/0), regeneration ticket #230

All 22 cells looked at. The remark canal-bank-ledges is followed: ledge-1 to ledge-6 stand at the given points and on the drop in the height map, both ends of each meet their lines, and the ways over the bridge and onto the water work are open. The earlier remark small-loop-rocks-closed still holds.

New: a `medium` for the cartographer (three raised shelves in the great chamber without a ledge) and a `low` (the green pool in H-11 may be a dry hollow). F001 (`low`, `compose`) stays open for the four bank line ends only; the outer walls now taper.

## Routes

- Bastok Mines to Korroloka Tunnel: I-7, H-7, over the bridge, G-7, F-7, E-7. Open all the way; the new ledges at the bridge do not look like walls across it.
- Crossroads to the water work and the four cells: H-7, H-6, I-6. Open; the closed strip south of the platform is its parapet.
- Crossroads to the great chamber: H-7, H-8, I-8, with the dead end in I-8. Open. In the chamber the shelves look like floor: raised.
- Great chamber to the round chamber in the northeast: I-8, J-8, J-9. Open, ends closed.
- Great chamber to the eastern tunnels: I-9, I-10, J-10, J-9, K-9, K-10. Open, every dead end closed.
- Great chamber to the southwest pool: H-9, H-10, I-10, I-11, H-11. Open by the east side of the small loop; the west side ends closed twice, as the editors asked. The pool: raised.

## Unsure

- **The shelves**: the last two reviews let them pass as low steps. I measured them this time. That nobody can get up comes from the data; nobody has tried it in the game. The game map draws no line there.
- **The pool**: `water.webp` is not in the reviewer's folder, so I could not check the water there myself. The 3D view shows no water surface in the canal either.
- **Canal banks**: if somebody finds in the game that people cannot drop onto them, F-03 asks for paler lines there.
- **29 drops without a line** in the list of `svgq.py finish`: each is at most 3 yalm long. By their places I read them as crates in the hall, sheds, rubble and short rock steps. I did not look at each one up close.
- **`walls.svg`** is named in the skill but was not in the folder; I used heights, texture and `barriers.geojson` instead.
""")
