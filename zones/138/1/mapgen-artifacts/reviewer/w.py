import json
d={"format":"remapster-review-delta/1",
"summary":"The map is its approved original with the changes this zone needs: the middle way at the west gate is open to 138/2, and the two low side ways beside it end at a wall. The way to Xarcabard [S] is open and named. No findings; one question for an editor stays with the cartographer's handoff low-floor-stairs.",
"remarks":{"cartographer:west-gate-way-open":"followed: at y 985 to 999 no line crosses the way, its floor runs on to x 672 (floor-11) and fades out, and the two low side ways are closed at x 732"},
"coverage":{
"S1":"The middle way is open, with its walls joined to wall-t26cf2 and wall-1. Both low side ways are closed at x 732 with nothing behind; in 3D each ends at a wall. The parts of floor-10, floor-11 and floor-12 west of the listed places belong to these same changes. Place 13 is pillars and lamps. The gate shows a grille in 3D, but the remark and the door _3u3 settle it as open.",
"S2":"Places 4, 9, 12 and 14 are cages, lamps and crates, too small to draw; the floor runs on under them. The unlined drops at (929, 1121) and (858, 1056) are crate stacks, seen in 3D. Door _3u2 is as narrow as in the original. The stairs at x 790 to 800 are a plain climb in the heights and in 3D; stops has an unseen wall across them, which the handoff low-floor-stairs puts to an editor.",
"S3":"Places 6, 8 and 11 are cages, lamps and crates, too small to draw. The unlined drop at (926, 858) is a crate stack, seen in 3D. Door _3u1 is as narrow as in the original. The north stairs are as those in S2, with the same open question.",
"S4":"Places 10 and 15 are pillars, lamps and a banner along the walls; the way keeps its width and the walls are the original's.",
"S5":"Places 7, 16 and 17 are pillars, lamps and banners along the walls; walls and stairs are the original's and match the heights.",
"S6":"The gate _3u0 is open, the way runs on to Xarcabard [S], both gate towers and the slanting outer wall join. Place 5 is pillars and wall pieces that change no floor.",
"S7":"The new tunnel floor to x 1491 is rightly left out: the game map ends the way near x 1350 and the drawing fades out at x 1384 (E-02). Arrow and name follow on, clear of all lines.",
"whole":"Beside the original only the west gate, the title and the exit's name differ. Game map, texture and walkable floor show no other way, wall, water or building. The arrow points east out of the tunnel and Xarcabard [S] is the name at its tip. The low floor in F-7 and F-8 that the data calls out of reach is not raised ground; it stays drawn as on the game map until an editor answers low-floor-stairs."},
"new":[],"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write('''# Review r0 of 138/1, Castle Zvahl Baileys [S]

No findings. All 7 spots and the whole map were looked at. The remark west-gate-way-open is followed.

## Routes

- Xarcabard [S] to the west gate and 138/2: K-8, J-8, I-8, I-7, H-7, H-8, G-8, F-8. Open all the way; the way fades out past the gate.
- Crossing in G-8 to the north hall and its small room: G-7, F-7. Open; the room's door is narrow, as in the original.
- Crossing in G-8 to the south hall and its small room: G-9, F-9, G-8. The same.
- North and south halls down the stairs to the low floor: F-7, F-9, F-8. Reads as open; see the first point below.
- Low floor to the west: F-8. Both side ways end at a wall, and read as closed.

## What I am unsure of

- **Stairs to the low floor.** The data has an unseen wall across both stairs, at x 793, y 859 to 869 and y 1112 to 1127. The heights show a plain climb of 4 yalms over about 8, and the 3D view shows nothing in the way. With the side ways shut, these stairs are the only way down that is drawn. If nobody gets past them, the low floor is out of reach and the drawing must change. Only a try in the game can tell; the cartographer's handoff low-floor-stairs asks an editor.
- **West gate.** The 3D view shows a grille in it. It is drawn open because of the remark and the door _3u3 in the zone's data; nobody in this run saw it open.
- **138/2.** Whether that map draws the gate open and the side ways closed too cannot be seen from here.

## Cleared up

- The 3 crate stacks behind the drops without a line were looked at in 3D. The other 4 drops on the list lie at the west gate's front, which is not floor.
- The floor past each end of the map is a shade darker from x 726 west and x 1304 east. It is hardly visible, so I raised nothing.
''')
