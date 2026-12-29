import json
c={
"E-6":"unchanged beside the new trunks, clean","F-6":"unchanged, clean","D-7":"unchanged, west edge clean",
"E-7":"trunk-1 right, its foot in the bite and the way west of it open","F-7":"unchanged, clean","H-7":"unchanged, tunnel-north clean","D-8":"unchanged, clean",
"E-8":"trunk-2 reaches the other bank and covers the whole way (F002)","F-8":"trunk-4 right, the gully's mouth west of it stays open; trunk-6 covers the way below it (F002)",
"G-8":"trunk-3 right; trunk-5 covers the whole way up to trunk-3 (F002)","H-8":"unchanged, clean",
"E-9":"trunk-12 right; the way south of it is covered by trunk-15 (F002)","F-9":"trunk-9 reaches wall-25 across the way (F002); foot of trunk-6 right",
"G-9":"trunks 10 and 14 right, the way between them open","H-9":"trunks 7, 8, 11 and 13 stand at the game map's places, ways open; F001 fixed",
"I-9":"unchanged, clean","J-9":"unchanged, clean","K-9":"unchanged, clean","E-10":"foot of trunk-15 right, its tip closes the way in E-9 (F002)","F-10":"unchanged, tunnel-southwest clean",
"G-10":"trunks 16 and 22 right; trunk-18 pokes in between the halves of the south pit (F002)","H-10":"unchanged, clean","I-10":"trunk-19 right, clean","J-10":"trunks 17 and 20 right, the way between them open",
"K-10":"unchanged, clean","L-10":"unchanged, clean","E-11":"unchanged, clean","F-11":"unchanged, clean",
"G-11":"trunks 23, 24 and 25 right; trunk-26 covers the way up to trunk-24 (F002)","H-11":"trunk-27 right; trunk-28 reaches wall-23 across the way (F002)","I-11":"unchanged, clean",
"J-11":"trunk-21 right, clean","K-11":"trunk-29 right, the way beside it open","J-12":"trunks 33 and 35 right; trunk-36 covers the way (F002)",
"K-12":"trunks 29 to 32 overlap over the bank as on the game map, the way east of them open; trunk-34 covers the way (F002)","J-13":"trunk-37 covers the way up to trunk-35 (F002)","K-13":"unchanged, clean"}
f={"role":"decorator","cell":"G-8","box":[834,1034,856,1080],"ids":["trunk-"+str(n) for n in (2,5,6,9,15,18,26,28,34,36,37)],
"severity":"medium","category":"readability","title":"Ten trunks close the narrow way they stand beside",
"text":"The trunks stand in the right places, but where the way is only some 13 to 26 px wide, one on its south bank reaches right across it to the opposite wall or trunk. No floor shows between, so the way looks shut: trunk-2 at (589, 963), trunk-5 at (845, 1053), trunk-6 at (721, 1085), trunk-9 at (812, 1145), trunk-15 at (685, 1213), trunk-26 at (850, 1438), trunk-28 at (1036, 1433), trunk-34 at (1357, 1563), trunk-36 at (1293, 1572) and trunk-37 at (1325, 1596). The height of 35 to 40 px that F001 asked for is too much there. The game map draws the lower trunk shorter and leaves a clear gap, as at (845, 1048) and (721, 1077). Right would be: the same drawing, shorter at these ten, foot kept where it is, the tip no farther than about the middle of the way, so that a clear band of floor runs past it; about 20 to 28 px high does it. trunk-18 closes no way, but its tip lies between the two halves of the south pit, on the root people cross: make it shorter as well, so that it ends below y 1274. The other 26 trunks are right as they are. Also in: E-8, F-8, E-9, F-9, E-10, G-10, G-11, H-11, J-12, K-12, J-13."}
d={"format":"remapster-review-delta/1","summary":"All 37 bare trunks of the game map now stand in their bites, in one plain drawing. Ten of them are so tall that they cover the whole width of a narrow way and make it look shut. Walls, floors, pits and tunnels are unchanged and right.",
"remarks":{},"coverage":c,"new":[f],"changes":[{"id":"F001","status":"fixed","why":"All 37 trunks are there, at the places of the game map and with the foot in the bite. That some are too tall for a narrow way is F002."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r1, Escha - Zi'Tah (288/0)

F001 is fixed: all 37 bare trunks are drawn. One new finding, medium, for the decorator: ten of them cover the whole width of a narrow way, and trunk-18 pokes in between the halves of the south pit.

## What I am unsure of

- **The height came from me.** F001 asked for 35 to 40 px. That fits most places but not the narrow ways. F002 asks for shorter trunks at eleven places only, so the trunks will differ in height, as on the game map.
- **Trunks over the wall line.** `decor-check` lists 36 trunks as lying on a wall. I take this as meant: each stands in its bite, as on the game map.
- **The row of trunks in K-12.** Trunks 29, 31 and 32 overlap. They stand over the bank and the way east of them is open, so I raised nothing.
- **Still open from r0, for the editors:** the spur at (1410, 1553) that only the game map has, the estimated west side of the great tree, and whether the pits hold water in the game.
""")
