import json
C,R,D="cartographer","reviewer","decorator"
B=lambda *b:{"box":list(b)}
o=[
("ledge-south-of-pond",[C,R],"A cliff with no wall line. The way from the south ends at a fence about 2.7 yalms up; the yard of the pond below it is at -4.1. In the picture the two read as one floor, and the walkable data joins them, but nobody can walk up there. Draw a ledge across, from about (310.2, 264) to (314.2, 264) in map units, joined to the walls on both sides. Three other tracing settings (waist 0.6, cliff drop 0.7, reach 3) do not bring the line either.",B(309.5,263,315,265.5)),
("rock-pillar",[C,D,R],"A rock pillar at the south shore of the pond, cut off near its foot by the trim: the small round hole. It stands about 8.5 yalms over the yard (top at 4.4) and stands where the leader of the label Devil's Finger starts on the game map, so it is probably that landmark (my reading, no data names it).",B(312,259.5,315,262.5)),
("abbey",[C,D,R],"Bellenorgue Abbey, the gold building of the game map: walls and main roof are kept. Its porch, lean-to and towers are cut because they hide floor people walk on, so the roof has a small hole in the south, where a tower stood, and small gaps at the north door. The building is whole there: draw a closed shape. The bent bridge at (268, 257) is the way up to its mound.",B(256,259,268,274)),
("huts",[C,R],"The huts in the yards have their roofs cut away; the wall lines are the outer walls of the houses. What looks like floor inside is the ground under the house: no floor in the data, nobody gets in. The open sheds beside them have their plank roofs cut too. Two such roofs, at (193.5, 224) and (335, 305), are named in the cover as floor no picture shows; they are roofs, not bridges. The game map draws neither huts nor sheds.",None),
("west-part-other-map",[C,D,R],"The game map draws a branch in the west (Maison de Beaulaurand, and the way from there to the gate at (194, 280)). This map's data has none of it: it belongs to map 85/0. Its floor stops at the passages near (136, 272) and (194, 280). The wall lines at the gate run together to a point at about (190, 280): that is no wall, the way goes on through the gate.",B(118,268,197,332)),
("river-bed",[C,R],"The dark channels are the river. People can walk in the shallow edges, which is why the floor there is in many small pieces. Overhanging banks are cut away; the wall lines step in and out there and are doubled in places. One line along each shore is meant. Lines across the river under the bridges are the sides of the bridges.",None),
("exit-road",[C,D,R],"The road past the gate to Jugner Forest [S] turns north-east in the data, to about (365, 176). The game map draws it straight north. It has no wall lines past (336, 200), beyond the zone line.",B(322,174,368,216)),
("dark-hollows",[C,D,R],"Black hollows at the ends of four dead ends, at (151, 252), (249, 309), (398, 281) and (283, 183): pits whose bottom is about 12 yalms down. No floor. The game map has gold spots at the first three and nothing at the last.",None),
("removed-by-trim",[R],"Shapes of the game map that the trim removes: the towers, porch and lean-to of the abbey, and the upper part of the rock pillar at the pond. They hide floor or stand over it. Bridges, gates and all else the game map draws stay. Trees, bushes and grass are gone too; the game map draws none.",None),
]
out=[]
for i,f,t,a in o:
    d={"id":i,"for":f,"text":t}
    if a:d["applies_to"]=a
    out.append(d)
json.dump(out,open('out/handoff.json','w'),indent=1)
