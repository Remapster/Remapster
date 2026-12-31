import json
d={"format":"remapster-review-delta/1",
"summary":"The map is its approved original with the changes this zone needs: the low floor round the raised halls is left out, both stairs end at a wall, and the middle way at the west gate is open to 138/2. The way to Xarcabard [S] is open and named. One low finding: the short side lines of both stairs east of the new walls are missing in the finished map.",
"remarks":{
"cartographer:low-floor-left-out":"followed but for one small part: wall-6 and wall-7 close both stairs at x 794, the low floor and its four outer walls are gone, the lines round the raised halls and landings stand, and wall-t26cf2 and wall-1 join the gate. The stairs' side lines east of x 794 are in drawing.svg but not in the finished map; raised as a new finding.",
"decorator:stairs-end-at-wall":"followed: the stair lines at x 790 and x 794 are gone, those at x 798 (stair-north-3, stair-south-3) stay, and nothing is drawn where the low floor was"},
"coverage":{
"S1":"The middle way is open to x 672 and fades out, with no line across it. wall-t26cf2 and wall-1 join the outer wall to the gate. The low side ways and floor-10 and floor-12 behind them are gone, as low-floor-left-out and E-11 ask; bare paper on both sides. Place 13 is pillars and lamps.",
"S2":"The raised cross is closed all round but for its ways west and east; its lines join at every corner. No rest of the low floor or its outer walls.",
"S3":"wall-6 closes the north stairs at x 794, the landing round them is whole, one stair line at x 798. The low floor is gone. The side lines from x 794 to 798 are missing in the finished map: new finding.",
"S4":"wall-7 closes the south stairs in the same way, one stair line at x 798, low floor gone. The side lines from x 794 to 798 are missing here too: same finding.",
"S5":"Places 4, 9, 12 and 14 are cages, lamps and crates, too small to draw; the floor runs on under them. The unlined drops at (929, 1121) and (858, 1056) are crate stacks. Door _3u2 is as narrow as in the original.",
"S6":"Places 6, 8 and 11 are cages, lamps and crates, too small to draw. The unlined drop at (926, 858) is a crate stack. Door _3u1 is as narrow as in the original.",
"S7":"Places 10 and 15 are pillars, lamps and a banner along the walls; the way keeps its width and the walls are the original's.",
"S8":"Places 7, 16 and 17 are pillars, lamps and banners along the walls; walls and stairs are the original's and match the heights.",
"S9":"The gate _3u0 is open, the way runs on to Xarcabard [S], and both gate towers and the slanting outer wall join. Place 5 is pillars and wall pieces that change no floor.",
"S10":"The new tunnel floor to x 1491 is rightly left out: the game map ends the way near x 1350 and the drawing fades out at x 1384 (E-02). Arrow and name follow on, clear of all lines.",
"whole":"Beside the original only the low floor with its walls and stairs, the west gate, the title and the exit's name differ. Game map, texture and walkable floor show no other way, wall, water or building; the low floor they still show is left out by low-floor-left-out. The arrow points east out of the tunnel, and Xarcabard [S] is the name at its tip."},
"new":[{"role":"cartographer","cell":"F-7/d2","box":[794,856,800,872],
"ids":["ledge-t3911f","ledge-t9bca6","ledge-t9e116","ledge-t05c31"],
"severity":"low","category":"missing",
"title":"The side lines of both stairs are missing east of the wall",
"text":"low-floor-left-out keeps the upper piece of the stairs with its side lines from x 794 on. drawing.svg has them, to x 798 at y 858 and 870, but map.svg ends them at the new wall-6 at x 794, so stair-north-3 at x 798 stands free with open floor at both ends. The likely cause: compose cuts a line that runs up to 4 px past another one, and these run exactly 4 px past the wall. The landing beside the stairs is about 1.5 yalms higher at x 796, so the line belongs there (W-05). Right: in the finished map the side lines reach the stair line at x 798, as in the original. Ending them at x 799 or 800, more than 4 px past the wall, may be enough; look at the preview, and if compose still cuts them, hand it on for compose. Also in: F-9, at wall-7 and stair-south-3, y 1114 and 1126."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write('''# Review r0 of 138/1, Castle Zvahl Baileys [S]

One finding, low. All 10 spots and the whole map were looked at. The remark stairs-end-at-wall is followed; low-floor-left-out is followed but for the short side lines of the stairs.

## The finding

- **Side lines of both stairs, F-7 and F-9.** The remark keeps them from x 794 on. The drawing has them to x 798, but the finished map ends them at the new walls at x 794. The likely cause is that compose cuts what runs up to 4 px past another line.

## Routes

- Xarcabard [S] to the west gate and 138/2: K-8, J-8, I-8, I-7, H-7, H-8, G-8, F-8. Open all the way; the way fades out past the gate.
- Crossing in G-8 to the north hall and its small room: G-7, F-7. Open; the room's door is narrow, as in the original.
- Crossing in G-8 to the south hall and its small room: G-9, F-9, G-8. The same.
- North and south halls to the stairs: F-7, F-9. Both end at a wall and read as closed; the single stair line is hard to read as stairs, but the remark asks for it. Raised: its side lines are missing.
- The raised cross, F-7 and F-8: both arms are dead ends with a wall all round.

## What I am unsure of

- **Cause of the missing side lines.** I compared drawing.svg with map.svg and know the 4 px rule from the style guide (W-04). I did not try whether a longer line survives compose.
- **Low floor.** That nobody gets past the stairs comes from Bev's try in the game. The data agrees: it has an unseen wall across both stairs at x 793.
- **West gate.** The 3D view shows a grille in it, as an earlier review and the cartographer's handoff say. It is drawn open because of the remark west-gate-way-open and the door _3u3 in the zone's data.
- **138/2.** Whether that map draws the gate open and the low side ways closed too cannot be seen from here.

## Cleared up

- The 4 drops without a line are the sides of 3 crate stacks. An earlier review looked at them in 3D; this one went by its word, the handoff small-things and the heights.
- The floor past the west gate is a shade darker from x 726 west. It is hardly visible, so I raised nothing.
''')
