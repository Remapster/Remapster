import json
A=["decorator","reviewer"]
h=[
("drops",A,"Four drops that the game map does not draw, each with a ledge line from wall to wall: ledge-1 in the hall (about 7.5 down to 3.5 yalms, east side low), ledge-2 (3 down to -0.5, south side low), ledge-3 (-1 down to -4.5, west side low) and ledge-4 (-6 down to -8.5, east side low). In mg view each is a rock step 2.5 to 4 yalms high, over the climb. They look one-way (E-09).",{"box":[905,868,1135,1205]},{}),
("one-way-loop-south",["reviewer"],"What reach calls an island here is the loop behind ledge-2 and before ledge-4: people drop in from the north and go on by dropping at ledge-4.",{"box":[911,1047,1048,1202]},{"meant":True}),
("one-way-loop-east",["reviewer"],"What reach calls an island here is the loop between ledge-4 and ledge-3: people drop in at ledge-4 and leave by dropping west at ledge-3, back towards the hall.",{"box":[1047,910,1240,1318]},{"meant":True}),
("hole-in-ledge",A,"The hole in the ledge (wall-2) leads down to the hall floor 28 yalms below. It is a hole, marked data-hole; the game map does not draw it. It gets no red arrow (W-11).",{"box":[834,898,848,913]},{}),
("under-the-ledge",A,"The hall floor runs on under the ledge to the west tunnel and the south-west tunnel. Its walls there lie on the outline of the ledge, so walls-hidden is empty: the one other piece, about 14 px across the mouth of the north tunnel at (848,871) to (859,879), came out as a line shutting that mouth and is left out. The rock pillar under the ledge at (846,888) is left out too. The two tunnels end at the ledge's edge on the map, but are open below it.",{"box":[804,866,868,924]},{}),
("dead-end-north-of-hall",["reviewer"],"The dead end over the hall stops a few px short of its true end, so that its line and the hall's do not merge.",{"box":[918,852,938,876]},{}),
("columns-and-hollow",A,"The three ice columns at about (928,776), (944,900) and (1216,1216) are plain floor in the drawing, as is the ice sheet in the north chamber. The dark hollow in the south-east has a soft rim and gets no ledge.",{"box":[916,744,1236,1240]},{}),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a,**x} for i,f,t,a,x in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Leujaoam Sanctum, 69/7, round r0

There were no remarks and no findings.

**Drawn.** All walls are natural and all floor is natural ground: the whole map is a rock cave. The walls follow the traced lines with far fewer points. The ledge over the west end of the hall is floor-L1. Both passages, to 69/4 and 69/10, are open and run on for 40 px. The gate _1xn is an open tunnel.

**Added to the game map.**
- Four drops with a ledge line (W-05): across the hall at x 923, and in the tunnels at (927, 1047), (1129, 928) and (1047, 1185).
- The hole in the ledge, through which people drop to the hall (W-11).
- The open west ends, which the game map closes.

**Left out on purpose.**
- The short covered wall across the mouth of the north tunnel: it read as a wall across the way (W-04).
- The rock pillar under the ledge, the ice columns, and small rocks and nooks (W-07, W-08).
- A line round the dark hollow in the south-east: its rim is a soft slope.

**Moved.** The dead end north of the hall ends a few px early, to keep it apart from the hall.

**Unsure.**
- The four drops: the walkable floor runs through them as one piece, but the heights show steps of 2.5 to 4 yalms within about 1 to 3 yalms. I judged from the heights and the 3D view that nobody walks up. If that is wrong, the lines go and the map has no one-way loops.
- The map does not show that the west and south-west tunnels meet the hall under the ledge, because the walls of both floors lie on one line there.
- The height tone is the default one. The south-east chamber, about 14 yalms below the main floor, has the same tone as it.
""")
