import json
c,r,d="cartographer","reviewer","decorator"
H=[
("lava-pools",[c,d,r],[214,193,260,313],"The bright orange is lava: a flat sheet 4 yalm under each chamber floor. It is real only where the floor has a hole: in H-7 a large pool at (252, 222) with a rock in its middle and two small ones at (244, 208) and (251, 209); in the south chamber a large one at (231, 305) with a rock and two small ones at (245, 297) and (244, 304). The orange squares outside the chamber walls are the same sheet running on under the rock: not part of the map. Nobody walks on the lava. The two thin slits at (240, 222) and (231, 293) are gaps between floor pieces, not pools."),
("false-straight-lines",[c],[214,190,262,316],"The straight wall lines across the chambers and tunnel mouths (x 236 and 260, y 193 in the north; y 289 and 313, x 260 in the south) follow the edges of the lava sheet under the floor. No wall stands there; cut them. At x 260, y 301 there is a real door wall as well, see door-wall."),
("door-wall",[c,r],[258,296,263,306],"A masonry wall with a double stone door closes the tunnel from side to side at (260, 301). The cut takes its upper part, so the picture hardly shows it. Draw the wall with an opening as wide as the door (6 yalm, about 14 px)."),
("step-I7",[c,d,r],[296,218,325,242],"At x 299 a rock face of about 4 yalm crosses the east tunnel. The tunnel goes on above it, then down to an open end at (320, 241), where the data stops and has no exit. The data finds no way for people onto the upper part; from above one could drop down the face. The trim shows it so that it can be drawn as a part nobody reaches (F-03). The wall preview has no lines for it: take them from the texture and height maps."),
("step-G8",[c,d],[213,246,229,254],"Rock face of about 4.5 yalm across the tunnel, high side north, seen in 3D: people can drop south, and the data shows no way back up. The wall preview draws a pointed corner out to (211, 251) here; the true edge is the round bay in the texture."),
("exit-ways",[c,r],[205,150,240,376],"Exits at (224, 167) north and (224, 363) south. Past each the trim shows a short piece of the tunnel (to y 154 and y 372) for the way past the exit; its straight end is our cut, not a wall. The tunnels go on from there in the data and are removed on purpose."),
("south-east-end",[c,r],[296,320,309,333],"The south-east tunnel is reached floor and stops at x 308 where the data ends. The data has no exit there. The picture's straight end is the end of the data, not a cut."),
("pillars-and-frames",[c,d],[214,176,325,353],"Carved pillars stand in the chambers, among them a pair before the north tunnel and a pair before the door. Frames of posts with a bar overhead stand in the tunnels, at (236, 181) and (236, 349) and above the step in G-8. The cut takes their upper parts, so the picture shows at most their feet. People walk between the posts."),
("removed",[r],None,"There is no game map to compare with. Removed: the rock ceiling everywhere, the upper parts of walls, pillars, frames and the door, and the tunnels further on past the two exits."),
]
L=[]
for i,f,b,t in H:
    e={"id":i,"for":f,"text":t}
    if b: e["applies_to"]={"box":b}
    L.append(e)
json.dump(L,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 64/0, Navukgo Execution Chamber, r0

One trim, `cave`. All floor people reach is one level: two chambers with lava pools, the tunnel between them, and four more tunnels. Nothing walkable lies over other walkable floor.

## What is removed

- The rock ceiling, 3 yalm over the floor.
- In the three stretches that nobody reaches, a ceiling cut at a fixed height, because `above` follows reached floor only. A first version with one cut sliced through them. They are the tunnel above the rock step in I-7 and the short ways past the north and south exits.
- The tunnels further on past those short ways.

The cover passes: 100% of the target and of all reached floor.

## Floor the cover lists as shown in no picture

- The lava sheet under both chambers, two large patches and two small: no floor. It shows as pools where the chamber floor is open.
- The tunnels further on past the two exits: left out on purpose.

## Wall lines

Default settings. Straight lines cross the chambers where the lava sheet ends under the floor. `city_deepest_line_yalm` 5 took away or shortened some and left others, so it is not set; the cartographer cuts them.

## Remarks and findings

None on this map in this round.

## Unsure

- The tunnel above the step in I-7: the data finds no way onto it, yet it leads to an open end. It may be where people arrive, and then drop down. If so, it needs full lines and a one-way arrow.
- The south-east tunnel ends at the data's edge with no exit.
- How far to show the tunnels past the exits: there is no game map to say, so 36 px and more are shown.
""")
