import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The map reads well and has all that the ticket and the six changed remarks ask for: bushes, the three tower stencils, the name of Whitegate, the Alzadaal name at its cave, the narrower road to Al Zahbi and the banner of Aht Urhgan. Every exit can be reached. One fault: the short way east in I-8 is dashed like a tunnel, though it is an open cutting under trees."
c="cartographer:";k="decorator:"
d["remarks"]={
c+"al-zahbi-road-width":"followed: walls along y 1267 and y 1293, floor with them, open end at x 1190, arrow and name kept",
k+"alzadaal-name-at-cave-mouth":"followed: two lines on the sea, straight leader along y 768 to a dot in the cave's mouth, no arrow",
k+"whitegate-exit":"followed: name in L-6, leader on the asked course to the middle of the room, no arrow; it passes clear of both names",
k+"ulhaba-signal-tower":"followed: stencil tower-aht-urhgan at the asked place, leader ends on it",
k+"bushes-not-trees":"followed: every thicket is filled with bushes, no tree is left",
k+"watchtowers":"followed: watchtower-aht-urhgan in F-9 and watchtower-whitegate in J-9, feet at the asked px, the room shows whole"}
d["coverage"]["I-8"]="ways round the thickets open; the short way east is dashed like a tunnel though it is an open cutting: raised"
d["new"]=[{"role":"cartographer","cell":"I-8/c3","box":[1165,1028,1194,1050],"ids":["floor-4","wall-1","wall-2","wall-3"],"severity":"medium","category":"wrong","title":"The open way to the east watchtower is drawn as a tunnel",
"text":"From the field at (1167,1041) to (1191,1040) the way to the east watchtower has the paper colour and dashed sides, which mean that something lies over it. Nothing does. In the 3D view from (1178,1039) looking east with pitch 35, and from (1194,1039) looking west, it is a cutting between two rock banks with open sky above; only bushes at its west mouth and trees leaning over hide it. The heights fall evenly from 15.6 yalm at x 1167 to 10.2 at x 1191, with no step. E-08 (2026-12-29, newer than the handoff hidden-way-east) says that a way which plants close in has plain walls, and that dashes are wrong where trees only lean over an open cutting. That the game map lets the way fade out here does not make it a tunnel. Right: floor-4 is natural floor like floor-1 and floor-2 beside it, without a seam. Its two sides are plain natural walls: the north one from the end of wall-8 at about (1168,1030) along y 1035 to wall-7 at (1191,1035), the south one from the end of wall-6 at (1167,1047) to (1191,1045). Both ends stay open and the course stays as it is."}]
d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 52/1, Bhaflau Thickets (regeneration ticket)

All 67 cells were looked at. There is one new finding, for the cartographer: the short way east in I-8 is dashed like a tunnel but is an open cutting. The changes the ticket asks for are all on the map: bushes, tower-aht-urhgan and the nation's banner. So are the six changed remarks.

## Routes

- Wajaom Woodlands to Al Zahbi: H-10, I-10. Clear.
- Wajaom Woodlands to the big field: H-10, H-9, H-8. Clear; the two rock steps leave a way between them.
- Big field to Aydeewa Subterrane (west): H-8, G-8, G-7. Clear; the new lane to the cave is narrow but open.
- Big field to Halvung and Ahmibi Watchtower: H-8, G-8, F-8, F-9. Clear.
- Big field to Aydeewa Subterrane (east): H-9, I-9, I-8, I-7. Clear.
- East cave to the east watchtower and Aht Urhgan Whitegate: I-7, I-8, J-9. Raised: the way looks like a tunnel in I-8.
- East cave to Alzadaal Undersea Ruins: I-7, H-7, G-7, G-6, F-6. Clear; the name now leads to the cave and not to the small field.
- Alzadaal cave to the dead end in F-7: F-6, F-7. It ends without a reason on the map, as on the game map. An unseen wall runs along its west side.
- Ulhaba Signal Tower stands off the ways, as on the game map.

## What I am unsure of

- **The way in I-8.** Earlier reviews let it pass as a covered way, because the game map shows no join there. The rule in E-08 is newer. An editor may still want the hidden way to look hidden.
- **The two beaches and the hills.** The data does not prove that players cannot get there. The drawing follows the game map.
- **The road to Al Zahbi.** The data has walkers on a strip narrower than the remark asks for. The remark counts.
- **East watchtower.** It stands north of its true place, as the remark asks, so that the room shows.

## Lines of the tools that are no findings

- Loose ends: six are the coast fading out, two are the open ends of the rock steps in H-8.
- Door _1g3 stands in the open mouth of the Alzadaal cave; door _1g0 has its opening in the room's outline.
- Names over water: the land has no room for them, or a remark puts them there.
- The Whitegate leader crosses one line more than N-11 allows, because the remark gives its course. On the map it does not cross the name Ulhaba Signal Tower.
- The west Aydeewa leader crosses the side of its cave and the pale ledge of the beach, for lack of room.
- Drops: inside the drawn floor, those at least 1.5 yalm high and 3 long are the feet of the two watchtowers and one bank of 1.6 yalm by the road to Al Zahbi, at (1135,1268), which runs along the wall. The rest that svgq lists are on the hills left out, or beside a drawn line.
""")
