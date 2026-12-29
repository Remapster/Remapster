import json
f='out/drawing.svg';s=open(f).read()
for a,b in [('M826,756 L826,779','M826,756 L826,773'),('M1018,869 L1018,890','M1018,871 L1018,890'),('M710,826 L720,837','M710,825 L722,840'),('M731,855 L740,869','M727,849 L739,872')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(f,'w').write(s)
def h(i,box,t,fr=("decorator","reviewer"),**k): return dict(id=i,**{"for":list(fr)},text=t,applies_to={"box":box},**k)
H=[
h("jeuno-way-closed",[440,612,700,780],"The exit to Port Jeuno is gone. The floor ends at x 672, where the walkable floor ends, with a natural wall across. The data shows no wall there: the line marks the end of the walkable floor. The neck behind and the bridge are left out (E-11); the coast is closed where the bridge began. The game map still draws the bridge and its name: add neither."),
h("north-shore-closed",[1230,655,1425,740],"A new wall without a gate closes the north shore. The land behind it is left out (E-11). The line along the sea stays, as coast."),
h("west-rampart",[755,615,812,845],"New rampart from cliff to cliff, with a walk on top that players reach, drawn as a strip on floor-L1. It is about 3 px wider than in the data, so that the walk shows. The gate (door _2q2) is at 769,757. Two flights of stairs lead up on the west side, their feet as I read them at 761,731 and 765,783: the outline is open there and the stairs are yours to draw. The hollow floor the data has inside the rampart is left out: no picture shows it."),
h("new-gates",[970,785,1450,1375],"Three more new walls, each drawn as one line and open at its gate: H-7 (_2q3), H-9 (_2q4), K-11 (_2q5). The ledge at 1007,1072 crosses the H-9 wall on purpose: the ground drops on both sides of it."),
h("campaign-fort",[995,835,1021,861],"The campaign fort: a new closed building nobody can enter. Its floor is an island on purpose. A landmark could help here.",meant=True),
h("side-cave-gone",[1525,1262,1602,1336],"The covered way at the end of the L-10 valley is gone, so the valley ends in a wall. The valley itself stays, though the data finds no path into it: a step of about 1.1 yalm at 1526,1273 is all that is in the way, and the game map shows the valley."),
h("rolanberry-zone-line",[576,832,694,928],"The zone line now lies at 689,860, a little east of the original's. The land and bridge beyond it are drawn as on the original."),
h("white-strips",[850,830,1165,1295],"The long white shapes on the texture map are not drawn, as on the original: the table of differences does not list them. The game map has a thin crack at the southern one.",("decorator","reviewer","surveyor")),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/replies.json','w').write('[]\n')
open('out/report.md','w').write('''# Report, map 98/0, round r0

No remarks and no findings this round. The drawing is the original's (120/0), changed at the places below.

## Changed
- **E-6, exit to Port Jeuno gone (rows 1, 60)**: the neck and the bridge are out. The floor ends where the walkable floor does, at x 672, and the coast is closed.
- **E-6 to F-7, new rampart (row 1)**: drawn with its walk on the upper level, the gate, and openings at the feet of two stairs. Three pieces of old wall it replaces are out.
- **J-6 and K-6, new wall (row 2)**: closes the north shore. The land behind is out, the coast stays.
- **H-7, H-9, K-11 (rows 3, 6, 20)**: three new walls, each open at its gate. One piece of old wall in H-7 is out.
- **H-7 (row 5)**: the campaign fort is a closed outline.
- **F-7 (row 9)**: the opening in the wall is narrower, to fit the new gate.
- **L-10 (row 11)**: the covered way is out and the valley ends in a wall.
- **Free-standing walls (rows 1, 5, 7, 8, 13, 16, 18)**: six moved to where they stand now, three added.

## Left as it was
- The other rows: changes at the towers and small forts (ladders, planks), sheds and crates, and small patches of ground. They are too small to draw, going by their size and names; I did not look at each one in 3D.
- D-7 (row 4): only the bridge's parts differ, and its way is the same.
- The land past the exit to Rolanberry Fields [S].

## Unsure
- The wall across the way at x 672 stands on open ground. The data shows no obstacle there, only the end of the walkable floor.
- The valley in L-10: a step of about 1.1 yalm keeps the data's path out. If players cannot get in, E-11 would have it left out.
- The feet of the two rampart stairs are read from 3D views and the walkable floor.
- The long white shapes in G-7 and I-9 to I-10 are not drawn, as on the original. I do not know what they are.
''')
