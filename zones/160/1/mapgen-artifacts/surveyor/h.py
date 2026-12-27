import json
C,R="cartographer","reviewer"
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
H=[
e("draw-from-caves",[C,R],"Draw the map from the trim caves. The trim exit-ramp is only there so that the ramp over the north-west hut shows; outside that ramp its picture and wall lines repeat caves less well: do not use them.",[120,70,402,432]),
e("ramp-past-west-exit",[C,R],"The exit z4g6 to the Temple of Uggalepih lies at (176, 144). West of it the data goes on: the ramp climbs from -6 to 25 yalms and winds over the north-west hut to (124, 160). The game map stops the way near (174, 138), and so should the drawing, with the short piece past an exit. In caves the ramp is cut off at about u 162: the ragged end there is my cut, not a wall.",[120,138,178,182]),
e("ramp-past-north-exit",[C,R],"The exit z4g2 to the Temple of Uggalepih lies at (224, 128). North of it the data goes on to (240, 76), up to 26 yalms; the game map ends the way soon after the exit.",[218,74,262,130]),
e("east-tunnel",[C,R],"The tunnel from the great hall to the Cloister of Tides is in the data, but the game map does not draw it. It is real floor and an exit way: keep it. The exit z4ge lies at (352, 288); the floor beyond it, to (400, 272), is past the exit.",[314,265,402,310]),
e("east-tunnel-drop",[C,"decorator",R],"Where that tunnel meets the hall the floor falls from about -7 to -12.5 yalms within 2 map units, at about (315, 277). It looks like a ledge people drop down into the hall and cannot climb. Taken from the heights, not tried in the game.",[312,273,319,281]),
e("round-huts",[C,R],"The two round huts are one open floor. The 8 white holes in each are the stumps of the pillars of a ring wall; between the pillars it is open, and a narrow way runs round outside it. I cut off the crown of the wall, with its fence, because it lay over these openings: it is 6 yalms up and no floor leads to it. The game map draws each hut as a plain round chamber without pillars.",[129,145,159,175]),
e("round-hut-south",[C,R],"The same hut as in round-huts. The tunnel to map 3 beside it lies about 10 yalms lower, and its edge runs under the hut at (315 to 318, 410 to 416): the hut is on top there. The game map draws the two apart.",[289,401,319,431]),
e("lantern-pillar",[C,"decorator",R],"A pillar of stone with lanterns stands in the middle of each hut, at (144, 160) and (304, 416); caves shows only its foot. The brief lists the lantern parts as doors _4gd to _4gi and a stairs and door passage to 160/0 at (304, 416): I saw neither door nor stairs there, only the pillar. Draw no wall opening for them.",[298,410,310,422]),
e("hanging-cloths",[C,R],"The crosses and bars the brief lists as level 1 pieces that cross the floor (P81, P92, P101 to P105, P85, P97, P1336, P2900, P1933, P46, P22, P24, P25, P28, P29, P107 to P110) are cloths and rugs hung from the ceiling. They are removed and are no floor: draw no bars and no dashed walls for them.",[190,170,358,374]),
e("small-holes",[C,R],"The small white holes at tunnel corners, such as (204, 213), (245, 213), (249, 250) and (265, 335), are solid rock behind the tunnel wall, with a thin strip of cut rock round them. They are no pillars and no ways: the wall follows the tunnel.",[185,205,325,382]),
e("pond",[C,"decorator",R],"The pond at the west end lies in a hollow; a low cave mouth opens in its west wall at (181, 337) and ends at (170, 337). Nobody reaches that cave. The game map draws water over both.",[169,320,208,346]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 160/1, Den of Rancor, r0

The cover passes: 98.98% of the whole floor; `caves` 98.98%, `exit-ramp` 98.62%. "Floor no picture shows" lists nothing.

## Trims

- `caves`: the whole map. The rock ceilings are cut 3 yalms over the floor. The cloths and rugs hung from the ceiling are dropped, and marked as no floor. The crown of the ring wall in both round huts is marked as no floor: it is 6 yalms up, no floor leads to it, and it covered the openings in the wall.
- `exit-ramp`: the ramp past the west exit to the Temple of Uggalepih. It winds over the north-west hut, so one picture cannot show both. The game map does not draw it.

No tracing setting was changed: the default lines follow the tunnels.

## Remarks and findings

There were none.

## Unsure

- `east-tunnel-drop`: that people can only drop from the east tunnel into the hall is read from the heights, not tried in the game.
- `round-huts`: that nobody gets onto the crown of the ring wall is also read from the heights.
- `lantern-pillar`: the brief has a passage to 160/0 in the south hut. I found only the pillar with lanterns.
- The game map does not line up exactly with the data; the positions are those of the data.
""")
