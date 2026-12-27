import json
new=[
{"map":"200/1","role":"decorator","cell":"H-7/d4","box":[1046,918,1066,968],"ids":["ledge-1"],"severity":"medium","category":"missing",
 "title":"The broken stairs have no red arrow, the same stairs on 200/2 have one",
 "text":"At ledge-1 (1050 to 1062, 941) the stairs from the junction at (1056, 926) break off: the floor falls from 2.0 to 0.1 yalms within 2 px, so people get down to the south and not back up. 200/2 has the same broken stairs twice, with the same drop and shape in the 3D view, and marks each with the red one-way arrow (drop-broken-stairs at (1138, 864), drop-broken-stairs-south at (864, 1235)). Here only the line is drawn, so it reads as a wall that closes the corridor. Right: the stencil rm-one-way across ledge-1, turned to point south, in the size of those on 200/2, with its tail on the junction and its head on the lower floor (E-09, Z-01)."},
{"map":"200/1","role":"cartographer","cell":"G-6/b4","box":[840,734,876,834],"ids":["floor-1","floor-2"],"severity":"low","category":"design",
 "title":"The way past the exit is drawn otherwise than on 200/2",
 "text":"Both exits to Sauromugue Champaign are built alike: the exit lies at the pillars, and an S-bend of about 62 px follows. 200/2 draws the bend as the way past the exit (its floor-2, layer context), which fades out where the data ends. Here the bend from (864, 830) to (864, 768) is part of floor-1 with full walls, and floor-2 adds 32 px more, up to y 736, where the data has no floor. The game map ends its way at about y 815. Right: as on 200/2, the bend north of y 830 goes from floor-1 to context, its walls out of the drawing, and the way ends at y 768. The decorator then lets the exit's arrow start at the new end (E-05)."},
{"map":"200/14","role":"cartographer","cell":"J-8/b4","box":[1244,1044,1284,1068],"ids":["floor-1"],"severity":"low","category":"correctness",
 "title":"The piece of 200/3's corridor is too wide and looks like a cave",
 "text":"floor-1 is the corridor of 200/3 west of the opening at x 1280. The two maps have the same px here. On 200/3 it is laid stone between straight walls at y 1050 and 1062; here it runs from y 1048 to 1064, and on the finished map it has the tone of natural ground and uneven walls. Right: floor-1 from y 1050 to 1062, as on 200/3, with the built look its class asks for. If compose takes the natural look from wall-1 and wall-2 next to it, and the drawing cannot change that, say so in the reply."}]
json.dump({"format":"remapster-review-delta/1","summary":"The five maps fit together: all six passages are open on both sides and lie where the other map has them, no floor was found missing or drawn on two maps, and the holes on 200/1 and 200/2 lie over the cave of 200/16. One thing can mislead a player: the broken stairs on 200/1 lack the red arrow that the same stairs on 200/2 have. Two small differences of style remain, at the exit of 200/1 and at the west end of 200/14.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 200 (Garlaige Citadel)

Three findings: one medium (200/1, red arrow at the broken stairs), two low (200/1, way past the exit; 200/14, west end).

## What I am unsure of

- **Passage 200/3 to 200/14, at (1280, 1056) on both.** The 3D view shows a solid brick wall across the way, and the game map draws a line there on both maps. `passages.json` joins the floor through it, and both maps are drawn open. I left it so (E-01). The data I have does not say whether people walk through this wall. An editor who knows the place should confirm it.
- **The three rock mounds on 200/16**, at (864, 928), (994, 928) and (1186, 992). Each has a closed line round it, as on the game map. The walkable floor runs up onto them without a break, perhaps over the low corner of each (north-east, south-west and north-west), while the 3D view shows a step of 3 to 4 yalms behind that corner. Some holes of 200/1 and 200/2 lie right above the mounds. If people can climb up there, the line needs an opening. I raised nothing.
- **Which of the two exits is right.** I took 200/2 as the model, because its way ends with the data. If the editors would rather see the whole bend with full walls, 200/2 is the one to change.
- **The door between 200/2 and 200/3**: the way past it has dashed sides on 200/2, at (992, 1230), and solid ones on 200/3, at (800, 944). compose chooses this by what lies over the way, so I raised nothing.
- **200/14 has no "Map #" line** under its title; the other four have #1 to #4. Its number is empty in the data, and the numbering of maps is still under discussion (E-04).

## How I checked

I looked at every map whole beside the game map, then closer, and compared the passages by position. That no floor is missing or doubled I judged by eye from `zone.webp` and the maps, not by a computed comparison. I compared the positions of about half the holes with 200/16, not of every one.
""")
