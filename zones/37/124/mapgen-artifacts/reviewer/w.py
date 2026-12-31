import json
c={
"E-5":"North arm of the west hall, wall closed at the sealed gate (640,646), as the 3D view shows; recess is only a few px","F-5":"Corner of the west hall, clean",
"G-5":"Top wall of the central hall, ledge-7 meets it, clean","I-5":"Mirror of G-5, ledge-8 meets the wall, clean","J-5":"Corner of the east hall, clean","K-5":"North arm of the east hall, closed at the sealed gate, clean",
"D-6":"West arm closed at its sealed gate; the side gate recesses at (560,738) and (560,806) are left out, see the finding on gate recesses",
"E-6":"Ramp up to the east between two ledges, open at its foot at x 666; loose ends there are right","F-6":"Ramp, ledges and gate at x 768 join; small light notch in the shadow where the ledge meets the wall",
"G-6":"Ramp between ledge-9 and ledge-7, open north and south as in the height map; loose ends are right","H-6":"North step of the middle floor with two columns, clean","I-6":"Mirror of G-6, ledges right",
"J-6":"Mirror of F-6, gate and ledges join","K-6":"Mirror of E-6, ramp foot open at x 1382","L-6":"Mirror of D-6, closed at the sealed gate; recesses in the finding",
"D-7":"Corner of the balcony hall, clean","E-7":"Gate at (640,900) open, its walls join; recess at (606,848) in the finding","F-7":"North chamber drawn as a plain square, its window bays are missing: finding",
"G-7":"Hall wall and west step with two columns, clean","H-7":"Middle floor, step shadow on all four sides, corners open, clean","I-7":"Mirror of G-7, clean","J-7":"Mirror of F-7, chamber without its window bays: finding","K-7":"Gate at (1408,900) open, walls join; chamber edge as in J-7","L-7":"Corner of the balcony hall, clean",
"D-8":"Outer wall, clean","E-8":"Balcony edge solid, wall under it dashed, door to the crossing open; shadow is cut straight at x 656: finding","F-8":"Crossing with four doorways, all open and joined","G-8":"Ramp between ledge-11 and ledge-13, right","H-8":"South step with two columns, hall wall, clean","I-8":"Mirror of G-8, right","J-8":"Mirror of F-8, doorways open","K-8":"Mirror of E-8; same shadow cut at x 1392","L-8":"Outer wall, clean",
"D-9":"Corner walls join, clean","E-9":"Gate at (640,1156) open, ledge-3 meets the wall; chamber in the F-9 finding","F-9":"South chamber drawn as a plain square, bays missing: finding","G-9":"Hall wall and tip of the west shaft, clean","H-9":"Hall wall only, clean","I-9":"Mirror of G-9, clean","J-9":"Mirror of F-9, bays missing: finding","K-9":"Gate at (1408,1156) open, walls join","L-9":"Corner, ledge-5 meets the wall, clean",
"D-10":"Ledge-3 and the ramp foot; its end tapers, the end across the ramp does not: finding","E-10":"Bent ledge with two columns, both ramps open","F-10":"Open arch at (768,1284), seen open in 3D; corridor walls join","G-10":"West shaft as a pit, bridge and ring stay floor; the bottom at 140 yalms has no way on and nothing drawn: rightly a pit","H-10":"The two shafts' outer edges, closed, paper between them","I-10":"East shaft as G-10; floor out of reach at its bottom is rightly a pit","J-10":"Door _11o open at 18 px, the width of the arch in 3D; the 37 px of the data cover the frame, so narrow is right","K-10":"Mirror of E-10, clean","L-10":"Outer wall and end of ledge-5, clean",
"D-11":"Corner of the low hall, clean","E-11":"Ledge-4 tapers beside the ramp foot, see the finding on ledge ends","F-11":"Ledge-4 meets the wall, clean","G-11":"South tip of the west shaft, closed","I-11":"South tip of the east shaft, closed","J-11":"Ledge-6 meets the wall, clean","K-11":"Mirror of E-11","L-11":"Corner of the low hall, clean"}
new=[
dict(role="cartographer",cell="F-7",box=[684,902,766,984],ids=["floor-7","floor-8","wall-tc63cd","wall-tc7e80","wall-t4074e","wall-t132e8"],severity="low",category="correctness",title="The four chambers lack their window bays",
 text="The chambers are drawn as plain squares, but in the texture map and the walkable floor each is cross-shaped, with floor bays under its windows. At F-7 the bays are at (704-730, 905-922) and (746-763, 938-964): 17 px (2.7 yalms) deep and at least 26 px (4 yalms) wide. W-07 lets a nook go only under 1.5 yalms deep or 2 yalms wide, so these are not shallow. The bay towards the hall, x 670-688, is part of the same shape. Right: each chamber's floor and wall step out to the back of its bays, in a few straight strokes, and stay closed there (the 3D view shows a wall under each window). Also in: F-9, J-7, J-9, and the edges in E-7, E-9, K-7, K-9."),
dict(role="cartographer",cell="D-6",box=[546,732,582,810],ids=["wall-ta5d2a","wall-tf9826","wall-t47df3","wall-tec8e1"],severity="low",category="correctness",title="Recesses of the sealed side gates are left out",
 text="The wall runs straight past the sealed side gates, though the floor goes on to the gate. By the walkable floor the recesses are about 12 px (1.9 yalms) deep and 33 px (5 yalms) wide, over the limits of W-07; the one at (549-577, 798-807) is about 9 px deep and may stay out. The gates are rightly closed; E-01 puts the wall line at the gate. West half: (547-580, 734-746), (602-614, 681-709), (602-614, 832-865), (666-678, 1191-1224), (703-731, 1246-1258); mirrored on the east half. Right: the wall steps back to the gate at these places, or a reply says why the straight wall reads better. Also in: E-5, E-6, E-7, E-9, F-10, J-10, K-5, K-7, K-9, L-6."),
dict(role="compose",cell="E-10",box=[572,1190,690,1352],ids=["ledge-3","ledge-4","ledge-5","ledge-6","ledge-t46733","ledge-te8836"],severity="low",category="design",title="Ledge ends at one ramp are drawn two ways",
 text="ledge-3 and ledge-4 end in a point, while ledge-t46733, on the other side of the same two ramps, ends square at (614,1236) and (688,1310). The ledges of every other ramp end square as well. By W-10 ends at an opening keep their width, so all four ends here should be alike. Also in: D-10, E-11, K-10, K-11, L-10 (ledge-5, ledge-6, ledge-te8836)."),
dict(role="compose",cell="E-8",box=[640,960,672,1100],ids=["ledge-tb26c4","ledge-t03a03"],severity="low",category="design",title="Shadow of the balcony is cut off at a straight line",
 text="The shadow at the foot of the balcony stops at an upright edge at x 656, above and below the balcony, with light floor from there to the wall at x 670. It looks like a patch on flat floor; H-06 wants it to fade out softly. The same light notch is beside the ledges at (742,746) and (742,798). Also in: K-8 (x 1392), F-6, J-6.")]
json.dump({"format":"remapster-review-delta/1","summary":"The map reads well: every hall, ramp, gate and both warp rings can be followed, the ledges match the heights, and the shafts are rightly pits. What is left are blemishes: simplified bays and gate recesses, and two small matters of ledge ends and shadow. The map has no names, as neither the game map nor the data gives any.","remarks":{},"coverage":c,"new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0, map 37/124 (Temenos)

Four findings, all low: two for the cartographer, two for compose. There is no game map, so shapes were judged by the texture and height maps, the floor data and 3D views.

## Routes

- West ring to the west low hall: G-10, F-10, E-10. Open arch at (768,1284), confirmed in 3D. Two ramps down round the bent ledge.
- West low hall to the balcony hall: E-10, E-9, E-8. Gate at (640,1156) is open; the balcony overhead has a solid edge and a dashed wall under it.
- Balcony hall to the north-west hall: E-8, E-7, E-6. Gate at (640,900) is open. The arms to the north and west end at sealed gates (raised: their recesses).
- North-west hall to the central hall: E-6, F-6, G-6. Up the ramp, through the gate at (768,772), down by the ramp between ledge-9 and ledge-7.
- Central hall to the middle floor: G-7, H-7. The four corners are the ways down, confirmed in 3D.
- Central hall to the west balcony: G-8, F-8, E-8. Down-ramp between ledge-11 and ledge-13; the crossing opens to both chambers (raised: their bays).
- East half, the same routes mirrored: I-6 to K-6, K-7, K-8, K-9, K-10, J-10, I-10. Door _11o at (1280,1284) is drawn open.

## Checks

- lint: 12 loose ends, all at the open ends of ramps; right.
- reach: one island, as the map has no exit in the wall; people arrive on the west ring.
- doors: _11o narrow; the arch is 18 px wide, the data's box includes the frame.
- decor-check: 8 columns stand on the ledge in the game too.
- drops: 12, all inside the two shafts.

## Unsure

- Whether anyone can walk at the bottom of the shafts. The data has flat floor there (140 and 156 yalms), but nothing is drawn; pits are the best reading. For an editor.
- Where the east ring leads: the data here does not say, so the map does not either.
- Whether an editor prefers the straight walls at the sealed gates to their true recesses.
- Floors at 158 to 166 yalms have almost one tone. That follows the tone's set minimum range, so it is not raised.
""")
print(len(c))
