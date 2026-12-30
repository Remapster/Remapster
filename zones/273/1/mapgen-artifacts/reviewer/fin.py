import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map has what the ticket asks for: the red arrows have a narrow, bright glow in which only the crossed ledge fades, and Outer Ra'Kaznar has its name and arrow. Two things are missing against the present style guide: the two-way arrow at the vine of the end chamber in G-11, and the line of the palisade that shuts the way in the south-east. The hooks at the exit ends are still there, for compose."
d["remarks"]={"decorator:outer-rakaznar-exit-open-question":"followed"}
d["new"]=[
{"role":"decorator","cell":"G-11/d1","box":[930,1358,990,1392],"ids":["ledge-8"],"severity":"medium","category":"missing",
 "title":"The climb up to the end chamber has no red two-way arrow",
 "text":"ledge-8 cuts the end chamber off with a full line and nothing says that people can get up there, so it reads as a closed cave. It is a climb: a thorny vine hangs down the rock face from its top to its foot at about (961,1368). mg view at 985,1377 (yaw 270, pitch 5, height -38) shows all of it, and at 970,1367 (yaw 270, pitch 10, height -38) its foot. The data has its climbing place close by, at (975,1406). E-09 asks for the two-way arrow at a rock face with a vine. Right: rm-two-way on decorations across ledge-8 at about (961,1369), lying west to east, one head on each level, small enough for the chamber (about 0.5 of the stencil), with 2 px free to the walls. The ledge keeps its line; no picture of the vine. The handoff no-arrow-hall says why there is none so far (it may work both ways); that is just what the two-way arrow is for."},
{"role":"cartographer","cell":"J-13/c4","box":[1300,1684,1356,1746],"ids":["floor-12","floor-19"],"severity":"medium","category":"missing",
 "title":"The palisade that shuts the way in the south-east is not drawn",
 "text":"The way looks open and seems to lead to an exit without a name, but a palisade of tied logs stands across its whole width, from rock to rock, at about (1307,1688) to (1305,1704). mg view shows it from both sides: at 1293,1692 (yaw 100, pitch 0) and at 1325,1705 (yaw 290, pitch -5, height -24). The texture has its log tops as a row of dots there, and the walkable floor stops at the same line. The data has no door, exit or passage there. E-01: a gate that never opens, with no exit behind it, is a wall line at the gate. Right: one built wall line along the palisade from the north wall to the south wall, where floor-12 meets floor-19. The way behind it can stay, as the game map draws it and this is no alternate, but as a part nobody can reach its sides are paler (F-03)."}]
d["changes"]=[
{"id":"F003","status":"fixed","why":"The glow is now narrow and bright. The walls beside all eight arrows have their full ink, and only the ledge fades where the arrow crosses it, as E-09 now asks."},
{"id":"F004","status":"open","why":"Still there, though faint: the lower side turns into the open end at Morimar Basalt Fields from (1434,679) some 9 px north, at Yorcia Weald from (1398,1151) some 6 px east, and as a shorter hook at Cirdas Caverns (1269,1220) and Marjami Ravine (858,1306)."}]
c=d["coverage"]
c["G-11"]="arrow to Marjami Ravine clear of all; ledge-8 is a climb with a vine and lacks its two-way arrow"
c["J-13"]="a palisade shuts the way at (1307,1696) and is not drawn; the rest is clean"
c["K-14"]=c["J-14"]="fading end of the way behind the palisade of J-13, otherwise clean"
c["H-5"]+="; no hook or stray line"
c["K-9"]="way to Yorcia Weald fades out, a faint hook is left at its end (F004); arrow and name clear of all"
c["J-10"]+="; faint short hook at the end of the way (F004)"
c["G-10"]="way to Marjami Ravine fades out, a faint short hook at its end (F004); arrow starts below it"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 273/1 Woh Gates

All 54 cells looked at. The ticket's points are on the map: the red arrows have the narrow, bright glow, only the ledge they cross fades in it, and Outer Ra'Kaznar has a name and an arrow. The map had no two-way arrow, so that part of the ticket could not be checked here.

New are two medium findings: the climb with a vine at the end chamber (G-11) has no two-way arrow, for the decorator, and the palisade across the way in the south-east (J-13) is not drawn, for the cartographer. F003 (glow over the walls) is fixed. F004 (hooks at the exit ends) stays open, low, for compose.

## Routes

- Kamihr Drifts to Yorcia Weald, by I-4, I-5, I-6, the bridge at I-7, J-8, K-8, K-9: open all the way. The faint lines across the bridge are the hall's walls under it.
- Kamihr Drifts to the great cave, by I-5 (red arrow), H-6 (red arrow), G-6: both drops read clearly as one way.
- Morimar Basalt Fields to Cirdas Caverns, by K-6, J-6, J-7, under the bridge, I-7, I-8, I-9, J-9: open.
- Middle hall to the great cave and the pool, by I-7, H-7, G-6, G-5, H-6, H-5: open; the pool is reached from the north ways only.
- Great cave to Outer Ra'Kaznar, by G-7, G-8, F-8, E-7, D-8: the arrows lead through the maze. The chamber is closed and the arrow starts behind its wall, see below.
- Gate hall to Marjami Ravine, by I-9, H-9, G-9, G-10: open.
- Gate hall to the end chamber, by H-9, H-10, H-11, G-11: ends at a line with nothing to explain it; raised (two-way arrow).
- Gate hall to the south, by H-10, I-11, H-12: the shaft with water and the south-west cave are clear ends. The way to J-13 looks open but a palisade shuts it; raised.

## Unsure

- **Outer Ra'Kaznar (D-8).** The arrow starts at the listed place, in rock some 25 px west of the closed chamber. E-04 would leave out a name whose place lies on no floor or door, but the ticket asks for this one and the remark outer-rakaznar-exit-open-question says to leave exit and label where they are, so nothing is raised. An editor has to settle the real way out: the 3D view shows a large built structure in the south-west corner.
- **The vine in G-11.** The data's climbing place lies some 40 px south-east of it. That players can use the vine freely both ways is taken from its look and that marker, it was not tried in the game.
- **The palisade in J-13.** The game map draws the way open. Nothing in the data opens the palisade, but whether an event does was not tried in the game.
- **The middle hall.** The data has unseen walls along the four ledges and both sides of the bridge, so no red arrow there is right as far as the data goes.
- **The water in the shaft (J-11)** still rests on the 3D view and the green of the game map; the data has no water there.
""")
