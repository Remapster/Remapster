import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is close to done: coast, plateaus, both caves, the tower, the great wall, conduits and sea stacks are where the data and the game map have them, and all three exits are open. One way between two plateaus is shut by its own wall lines at (976, 904), and the name Delkfutt's Tower stands between the arrow to Behemoth's Dominion and its label. The rest are blemishes."
d['new']=[
{"role":"cartographer","cell":"H-7/a3","box":[966,894,990,920],"ids":["wall-t0e387","wall-tdef6e"],"severity":"high","category":"wrong","title":"Two plateau walls touch and shut the way north-west of the pit",
"text":"At (976, 904) the inked lines of wall-t0e387 (its point 979,905) and wall-tdef6e (between 970,894 and 976,918) run into each other, so the way from the great wall's field to the pit looks closed. The walkable data is open here, 7 px wide at y 904 (x 972.6 to 979.6), 8 px at y 908 and 12 px at y 896, and the game map draws an open way. Both lines follow the floor's edge exactly, so their width and uneven edge use up the gap. Right: a clear strip of floor, about 3 px or more, all along. Move the lines outward onto the plateaus here, for example wall-t0e387's point 979,905 to about 982,905, and give wall-tdef6e a point near 970,906. Check it in map.svg, because reach counts the thin line only and says it is open."},
{"role":"decorator","cell":"D-5/a2","box":[336,486,701,662],"ids":["place.delkfutts-tower","exit.zone_line:z3i2"],"severity":"medium","category":"readability","title":"Delkfutt's Tower stands between the Behemoth's Dominion label and its arrow",
"text":"The exit arrow at y 656 has the name Delkfutt's Tower (y 591 to 626) right above its tail, and its own label Behemoth's Dominion only above that, 82 px away. A player reads the arrow and the cave as the way to Delkfutt's Tower. Right: nothing stands between an exit's arrow and its label. The free land north of the cave, about x 590 to 750 and y 490 to 572, looks wide enough for Delkfutt's Tower in two lines; it may then need a leader to the tower. Another place is as good, if the arrow's nearest name is Behemoth's Dominion."},
{"role":"cartographer","cell":"F-8/d2","box":[812,998,824,1009],"ids":["wall-t6d981","wall-t12e16"],"severity":"low","category":"readability","title":"Notch in the coast where two walls meet",
"text":"wall-t6d981 and wall-t12e16 share the end point (817, 1004), but their uneven ink does not close there: at zoom 12 a sliver of floor shows between two blunt ends. The game map has one unbroken shore. Right: one continuous line; let one of the two walls run on past this bend, so that they do not meet at it."},
{"role":"compose","cell":"G-6/b3","box":[832,704,960,832],"ids":["floor-1"],"severity":"low","category":"design","title":"Slope shading shows stepped contour lines on the snow",
"text":"On the nearly flat fields the shading draws fine nested lines with straight runs and 45 degree corners, like the contours of a height map. From zoom 4 they look like a scan, not like a drawing by hand. The style guide asks for an even tone on flat floor and for tones that read as smooth. Right: the shading is smoothed, or left out below a small slope. Also in: G-5, G-7, G-8, H-6, H-7, H-8, I-7, I-8."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 126/0 Qufim Island

Four findings: one high (cartographer), one medium (decorator), two low (cartographer, compose).

What I am unsure of:

- **Where Delkfutt's Tower can go.** I estimated the free space north of the west cave from the pictures and did not test it with the label check. There the name is about 120 px from the tower, so it may need a leader.
- **The exit label Lower Delkfutt's Tower.** The label check flags it for the grid line y 832 and for touching the tower. The letters are clear of both, so I raised no finding. An editor may see it more strictly.
- **The tower is about 60 px shorter than on the game map.** It keeps the walked floor of the west cave visible, which the style guide puts first, so I accepted it.
- **conduit-6** follows the game map and lies about 9 px from the data. In the data's place it would lie against the cave, so I left it.
- **Slope shading.** The stepped lines hardly show at normal size. Whether they matter is for the editors.

The tools' other lines are no faults: the eleven free wall ends are the game map's or end at a landmark, the four islands in reach are floor nobody walks on, and the decor that lies on walls is the conduits and the great wall. Of the drops with no line, I looked only at the tallest: the pit's east edge and the shore near (806, 1010).
""")
