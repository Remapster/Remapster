import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is right and readable. The four roads past the exits run straight and end open with their arrows in line, and both banks beside the shrine have their upper step. Only a pale patch on the floor of the north round chamber is left, which is for compose and the editors."
d['remarks']={
"cartographer:exit-roads-shorter":"followed: the four roads end open at x 922, x 942, x 1238 and y 806, with no bend and nothing drawn behind",
"cartographer:bank-upper-step":"followed: ledge-7 and ledge-8 run inside the lower ledges, from the wall to an open end; the heights show a step of about 1.5 to 2 yalms under them and a slope past their ends",
"decorator:exit-arrows-along-roads":"followed: each arrow starts about 4 px past its road's end and goes straight on; Halvung stands above its arrow and Wajaom Woodlands has its place at the three ways"}
d['new']=[{"role":"compose","cell":"G-7/d2","box":[944,864,984,900],"ids":["floor-1"],"severity":"medium","category":"wrong",
"title":"A pale, square-edged patch on the floor of the north round chamber",
"text":"On the floor of the round chamber lies a lighter patch with straight edges and steps, about (944,864) to (984,900), as if a platform stood there. The drawing has one plain floor and the decor nothing at this place. The ground is level: about -8.7 yalms at the rim and -8.3 in the middle (handoff round-chambers). The height map has no value in the middle of the chamber, and three bits of root at about +5 yalms near (946,868), (963,871) and (979,882); the patch lies round these three, so the shading probably takes their height for the empty floor beside them. Right: one even tone from wall to wall (H-01, H-04), as in the south round chamber at (896,1088). Also in: H-7."}]
d['changes']=[{"id":"F003","status":"fixed","why":"Looked at all four arrows: the walls beside them keep their full ink, the ledge fades only where the arrow crosses it, as E-09 has it, and the three in the tunnels are smaller. one-way.hall keeps its size, with its head in the open hall."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 68/3 (Aydeewa Subterrane), regeneration ticket

All 25 cells were looked at. The three changed remarks are followed. F003 stays fixed. One new finding, for compose: a pale patch on the floor of the north round chamber (G-7, H-7).

## Routes

- Halvung (E-6) to the way to Wajaom Woodlands in G-6, by E-7, F-7, G-7: open all the way, both ends clear.
- G-7 past the north round chamber to the round hall, by H-7, H-6: open. The pale patch in the chamber looks like a platform; raised.
- Round hall to the passages to 68/5, by H-6, G-6, G-5, H-5: both passages are open, but a ledge with a red arrow lies before each, so people only come in there. The heights agree (2 to 3.5 yalms).
- F-7 to the great chamber, by F-8, G-8, G-9, H-9, G-10: open. The arrow in G-8 points at the cave but ends about 9 px before it, as on the game map.
- Great chamber to the shrine (G-10) and to the pond (H-10), by H-11: both ends explain themselves. The banks beside the stairs read as steps, with their open ends where the ground slopes.
- Way to Wajaom Woodlands in G-8 to H-9, by H-8: open, down over ledge-1 with its red arrow; the way east at the junction leads back round.
- H-9 to the way to Wajaom Woodlands in J-8, by I-9, J-9, J-8, I-8: open. The two half-width ledges leave a way beside them.
- J-8 to the passage to 68/7, by K-8: the ledge with its red arrow lets people only come in from there. The stub to the south (K-9) and the chamber to the north are plain dead ends in the data too.

## Checks

- lint: the five loose ends are ledge ends at a slope or beside an open way, on purpose.
- drops: the places listed are columns, roots and the side of the stairs, no missing ledge.
- decor-check: the tower's front lies on wall-2 on purpose.

## What I am unsure of

- **The one-way drops.** They are judged from the heights and a simulated walker, not tested in the game. If people can get up one, its red arrow has to go.
- **The low banks at the walls** in G-8, H-8, J-9 and K-8. They have no line. They are about 2 yalms high and about 10 px wide, right at the limit of W-05. That of K-8 is up to about 12 px from the drawn wall, and falls in one step of about 1.8 yalms in places. An editor may want a line there.
- **The cause of the pale patch.** The roots in the height map fit its place, but I have not seen how compose works it out.
- **The arrow to the west in G-8.** It points away from the shared name, as the remark and the game map have it. A player has to guess that it is Wajaom Woodlands too.
- **Shallow water in the great chamber.** The dark hollows beside the shrine are left out, as the game map shows plain ground.
""")
