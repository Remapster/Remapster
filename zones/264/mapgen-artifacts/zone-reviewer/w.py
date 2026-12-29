import json
def f(m,role,cell,box,ids,sev,cat,title,text): return dict(map=m,role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
new=[
f("264/3","cartographer","H-8",[852,892,1300,1276],["floor-1","wall-9","wall-10","wall-11","wall-31","wall-32","wall-37"],"high","wrong",
"The floor is a block of terrain squares, and the walls round it have gaps",
"floor-1 follows the square edges of the game's terrain, not the walls. The high grass banks behind the walls have the floor's colour, also inside the island at (950, 1088), and the floor ends in straight steps, such as at (1108, 1148) and (916, 1212). On the ten other maps the floor stops at the walls and the banks are paper. So a player who comes from 264/2, 264/4 or 264/5 cannot tell way from bank here. "
"The walls also leave gaps that look like ways: at (1055, 1100) between wall-9 and wall-10, and at (951, 1168) between wall-11 or wall-32 and wall-10. In the height map the sunken way lies at about 0 yalms and the bank behind both gaps at 5 or more. "
"Right: floor-1 runs along the inner wall line, as on 264/11, with the island cut out; both gaps are closed; the four passages and their floor (floor-2 to floor-5) stay as they are, as they line up with the other maps. Also in: G-8, G-9, G-10, H-9, I-7, I-8, J-7."),
f("264/3","cartographer","H-9",[857,898,1262,1237],["wall-23","wall-24","wall-25","wall-26","wall-27","wall-28","wall-29","wall-30","wall-31","wall-32","wall-33","wall-34","wall-35","wall-36","wall-37"],"medium","design",
"Second wall lines beside the first ones, and loose ends",
"Along many ways a second line runs 5 to 10 px behind the wall: the top of the same bank. Others end loose on the bank, such as wall-35, wall-36, wall-30 and wall-31. No other map of the zone draws the banks so: there each side of a way is one line (Z-01). The strips between the two lines read as narrow ledges to walk on. "
"Right: one line at the foot of each bank, joined from corner to corner, as on 264/2 and 264/11. Look at each of the named walls: keep a piece only where it is itself the edge of the floor or closes a gap. Also in: G-8, G-9, H-7, H-8, I-7, J-7."),
f("264/8","decorator","I-11",[1112,1331,1127,1362],["root-barrier","root-barrier-a","root-barrier-b","root-barrier-c","root-barrier-d"],"medium","wrong",
"A door of roots is drawn across the way here, and on no other map",
"The roots across the way at (1120, 1344) are the door _7b2 in doors.md. The same roots, seen in 3D, stand on 264/3 at (1204, 924) and (884, 1180), doors _7b0 and _7b3, and on 264/9 at (908, 1168), door _7b1. Those maps leave the way open there. So a player reads this one way as blocked and the three others as free. "
"The map draws no door symbols, and the way at a door is open (R-03). Right: the way open and empty here too, as on 264/3 and 264/9: take out the five shapes named."),
f("264/2","decorator","G-8",[888,983,914,1006],["great-tree-north","great-tree-north-trunk","great-tree-west","great-tree-west-trunk"],"low","design",
"The big tree at the bend is drawn in another way than on 264/8",
"Here the big tree is a dark, angular ring with an angular one inside. On 264/8 the same kind of tree at the same kind of bend is a brown, rounded outline with a dot in it, such as big-tree-nw. One kind of thing has one style (Z-01). Right: draw the two trees as on 264/8, rounded, rm-s-decoration with the dot; the wall round them stays. Also in: G-9."),
f("264/11","decorator","J-8",[1206,1020,1264,1077],["root-hollow.grain"],"low","design",
"The hollow tree at the dead end has grain lines only here",
"The hollow tree round the dead end stands on 264/2 at (970, 1175) and 264/6 at (1080, 840) as well, as a plain outline. Only here it has three brown lines inside. Right: the plain outline, as on the two others (Z-01)."),
f("264/1","compose","H-2",[960,190,1090,236],[],"low","design",
"Only this map has \"Map #1\" under its title",
"264/1 has the line \"Map #1\" under the title banner; 264/2 to 264/11 have none. exits.json has the map number 1 here and null on the others. How maps are numbered is still under discussion (E-04), but the maps of one zone should be alike: a number on all or on none."),
]
json.dump({"format":"remapster-review-delta/1","summary":"The 15 passages between the 11 maps line up and are open from both sides, and the 8 ways that end at a door without a second map are open too. 264/3 does not fit the others: its floor is a block of terrain squares and its walls have gaps and double lines. One door of roots is drawn on 264/8 but not on 264/3 and 264/9; the rest are small differences in how trees and titles are drawn.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, 264 Yorcia Weald [U]

All 11 maps were looked at whole beside the game map, and each of the 15 passages with a door from both sides. They line up and are open.

Raised: 264/3 (floor and gaps, high; double wall lines, medium), 264/8 (door of roots, medium), and three low ones on 264/1, 264/2 and 264/11.

## Unsure

- **Doors of roots** (_7b0 to _7b3): I take them for doors that open, as doors.md lists them, and ask for an open way on 264/8. If they stay shut for a player, the opposite is right: draw them on 264/3 and 264/9 too.
- **Big trees at the bends**: 264/8 and 264/2 draw them. The texture shows like trees on 264/5, 264/7, 264/9 and 264/10, where only the wall goes round them. The game map is too faint to say whether they are landmarks, so I raised only the two ways of drawing. An editor may want them on all maps or on none.
- **Woods**: the wood is dense and wide on 264/1 to 264/3, thin on 264/9 and open to the south-west on 264/4. The game map is blurred there, so I raised nothing.
- **Eight ways with a door and no second map** (on 264/1, 264/2, 264/4, 264/6, 264/7, 264/10 twice, 264/11): they are drawn open with no name. I take them for warps inside the zone; the data given here does not say where they lead.
- **"Map #1"** on 264/1 comes from the map number in its data, so it goes to the editors, not to a role.
""")
