import json
D=["decorator","reviewer"];R=["reviewer"]
e=[("beds",D,"The strips and patches between the walkway edges and the stone hall walls are the waterway's bed, at -5 yalms, about 10 under the walkways. Nobody reaches it, so it has no floor here on purpose. The game map draws all of it green; in the 3D data it is dry stone with no water surface. The decorator decides on its fill. Every bed is closed by the lines round it, also the four openings in the crossing of the south-west hall. The ground between two halls is solid and stays paper.",{"box":[576,672,1376,1368]}),
("south-room",D+["surveyor"],"The south room and its way east are drawn on purpose although the texture, heights and walkable floor lack them: the cut gives them to no map, but the zone's 3D shows them open from the middle hall, and the game map draws them. Their shape comes from mg view --of zone and the game map, and fits both by eye; it is not measured from the floor data. Tools that compare with the data will report it.",{"box":[1032,1112,1284,1244]}),
("south-room-stairs",D,"Stairs climb east here, from about x 1248 to the end at 1280, over the full width of the way (y 1175 to 1193). The game map marks them with one cross line. The 3D ends in the dark at the top, no exit or passage is listed, and the game map closes the end, so the way is closed.",{"box":[1248,1175,1280,1193]}),
("south-east-end",D,"The way ends at a carved stone slab and is closed, as on the game map. The chamber behind it is in no map's cut, and no passage is listed.",{"box":[1248,1303,1282,1321]}),
("ramps",D,"The three walkways into the crossing of the south-west hall slope between 5.8 and about 1 yalm. The one at the north-west is a ramp of planks without steps (seen in 3D), and the heights of the other two run just as evenly. No stairs there.",{"box":[799,1151,993,1345]}),
("gates",D,"Where a walkway goes through a gate between two halls, the walls of the gate's neck stand about 7 px outside the walkway. They are left out and the hall walls end on the walkway's edge, as on the game map.",{"box":[576,672,1376,1368]}),
("left-out",R,"Left out on purpose, as on the game map: the stone pillars beside the platforms of the three big halls, the small buttresses at the hall walls, the roof beams and leaning planks (level 1 in the brief), and the crates with their low stages. What svgq drops still lists beside walked floor is these things.",{"box":[576,672,1376,1368]}),
("door-77w",R,"Door _77w at 1408,1632 has no line and no opening: this map has no floor there and its game map draws nothing.",{"box":[1395,1620,1420,1645]})]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a) for i,f,t,a in e],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Rala Waterways [U], map 259/5: cartographer, round r0

There was no feedback and no finding.

## Drawn
- The walkways and platforms as one level of laid floor, with a ledge along every edge, and the stone halls round them as a second set of walls. All lines are straight and lie on the game map's.
- The four passages (259/4, 259/10, 259/13, 259/14) are open and run on 36 px. All four are marked as covered, because a round gate stands over each. Compose did not see the east gate, as its mesh belongs to map 14.
- The south room and its way east. This map's data lacks them, but the zone's 3D and the game map have them.

## Moved or left out on purpose
- The neck walls at the gates between halls: the hall walls end on the walkway's edge instead.
- Pillars, buttresses, roof beams, leaning planks, crates and their low stages.
- The scrap of floor near 1296,1280, and anything at door _77w: no walkable floor there.
- The waterway bed has no floor, as nobody reaches it. Its fill is the decorator's.

## Unsure
- The south room's exact lines: taken by eye from 3D views and the game map, not measured from floor data. Check them when the cut is mended.
- The ends of the south room's way and of the south-east way: closed as on the game map. No data says where the stairs or the carved slab lead.
- Whether the bed should look like water: green on the game map, dry in 3D.
""")
