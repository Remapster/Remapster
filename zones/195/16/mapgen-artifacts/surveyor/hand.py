import json
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C,D,R="cartographer","decorator","reviewer"
out=[
h("spiral-dead-ends",[C,R],"The curled way and the way east to map 195/17 do not meet: two dead ends with thin rock between them, about 4 yalms high (at 379,374.6 and 373,377). walkable.floor-L0.png shows them joined; the texture, the heights and the game map show them apart. Draw a wall between them. The preview's lines here are broken and one runs from one way to the other.",[368,368,384,384]),
h("exit-over-cave-bend",[C,R],"The corner of the exit corridor (floor 28 yalms) lies over the bend of the cave loop (floor 2 to 5 yalms). They touch in the picture but are not connected. The corridor is the upper one, with solid edges; the cave runs on under its corner, about 1 map unit of it hidden.",[325,277,331,283]),
h("missing-corridor-lines",[C],"Where the built corridors slope, most of the preview has no wall lines (the way to each exit, and the ways at C-4 and D-4). The walls are there: follow the floor's straight edges in the texture. Other tracing settings gave only short pieces.",[94,110,142,156]),
h("corridor-ribs",[C,R],"Thin bright bars across the sloping built corridors, one about every 4 map units, are the arches of the ceiling left standing. No steps, no walls.",[94,110,142,156]),
h("crossing-platforms",[C,D],"In the middle of three of the five linked chambers stands a low stepped platform, open on four sides, about 1.2 yalms high. The short crooked lines in the preview are its corners. The floor goes on over it. The small pale rectangles in the other two chambers are coffins.",[404,324,444,332]),
h("door-frames",[C,R],"Each chamber doorway has a stone frame narrower than the corridor. Its lintel and the ceiling over it are removed; the feet of its posts remain as small outlines. The doorways are open.",[402,306,446,350]),
h("cut-at-passages",[C],"The straight ends of the floor at (368,408), to map 195/14, and at (384,376), to map 195/17, are where the data was cut, not walls.",[366,372,386,412]),
h("shafts",[D,R],"The west end of the way at (374,376) has an open shaft in its ceiling. The caves at (328,328) and (376,280) have four such holes each in the ceiling, black in the untrimmed view. They probably come from the pits of the map above, so people would land here; I did not check where they start. The trim removes them, and no floor of this map is lost.",[320,272,384,384]),
h("removed-shapes",[R],"The trim removes ceilings, upper walls, lintels and shafts only. No shape the game map draws is removed.",[30,110,480,416]),
]
json.dump(out,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 195/16, The Eldieme Necropolis, round r0

## Trim

One trim, `crypts`, shows the whole map: 99.4% of the floor is visible (98% needed), and no patch of 20 square map units or more is missing.

- One `cut`, 2 yalms over the floor, takes off ceilings and upper walls. At 3 yalms the overhanging cave walls hid too much (97.0%).
- Eight `notfloor` boxes, one for each area of built chambers, cover the tops of the door frames and the ceiling over them, 4 to 12 yalms over the floor. The data counts them as floor. That raised the cut and left the lintels standing in the doorways. They take 120 square map units out of the count, none of it at walking height.
- Tracing stays at the defaults. Three other settings were tried; none brought back the missing corridor lines.

## Remarks and findings

None in this round.

## Unsure

- Shafts: the holes in the ceilings probably lead down from pits on the map above. I did not check where they start (`shafts`).
- Spiral at L-12: I read it as two separate dead ends, against the walkable data (`spiral-dead-ends`).
- The sloping built corridors have few wall lines in the preview; the cartographer has to draw them from the texture (`missing-corridor-lines`).
- The exit corridor at J-9 hides a corner of the cave loop below, too little for a trim of its own (`exit-over-cave-bend`).
""")
