import json
D,R='decorator','reviewer'
H=[
("two-halves",[R],"The map is two separate halves with no way between them on this map and no exit. People come and go by the wells and hatches. The two islands of svgq reach are these halves.",{"box":[430,840,935,1205]},True),
("two-halves-east",[R],"The east half, see two-halves.",{"box":[1115,750,1620,1298]},True),
("floor-not-room",[D,R],"The floor behind the doors is drawn as floor with walls, not as rooms: the game map draws the halls and corridors, and the inner corridor joins two halls. The inner corridors, slab chambers and channel chambers are not on the game map; they come from the data.",{"box":[430,840,935,1205]},False),
("wells",[D,R],"The two wells with railing and ladder are holes: mg view --of zone shows a walked corridor of a lower map at the foot of each.",{"box":[446,1016,462,1032]},False),
("well-east",[D,R],"The east well, as in wells.",{"box":[1586,1016,1602,1032]},False),
("hatches-west",[D,R],"Two open hatches, drawn 8 px wide (the frame is 7) so that the fill shows. They open into a large chamber of a lower map with a walkway round it: holes.",{"box":[880,887,918,912]},False),
("hatches-east",[D,R],"Two open hatches, as in hatches-west.",{"box":[1130,1143,1168,1168]},False),
("channel-west",[D,R],"A channel sunk 2 yalms, with two short outlets at the east and south wall. The brief lists it as water at 22.0, so it has lines and no floor; in the 3D view its bottom looks like dark stone and no water surface shows. Decorator: judge whether it gets water. The slab people walk over between the channel and its outlets is plain floor.",{"box":[874,862,930,930]},False),
("channel-east",[D,R],"The same channel mirrored, see channel-west.",{"box":[1118,1118,1174,1186]},False),
("store-racks",[D,R],"The long closed shapes in the four halls are store racks 8 yalms high, one shape per row, with no floor inside. The game map leaves them out; people walk round them. The gap of about 1 yalm between rack and hall wall is closed on purpose.",{"box":[708,849,828,943]},False),
("blind-stubs",[R],"The stubs of floor outside the halls (north, south, and one at the side of the south-west and north-east halls) are left out: the hall walls are closed there in the 3D view of the south-west one, and no door is listed.",{"box":[752,830,784,853]},False),
("east-corridor-ends",[D,R],"The corridors behind doors _0rc and _0rd end open where the data ends, with no exit or passage listed. The loose wall ends there are meant. Not known whether people can get in.",{"box":[1342,750,1475,1296]},False),
("chamber-doors",[R],"Doors _0r0, _0r1, _0ra and _0rb stand about 4 px inside the corridor; their openings are drawn in the chamber wall, 16 px wide.",{"box":[497,984,527,1064]},False),
("steps-to-wells",[D],"Steps, 1 yalm down from the round chamber to the well chamber, across the way at x 482 to 493, y 1011 to 1037, and mirrored at x 1555 to 1566. Left as plain floor.",{"box":[480,1009,495,1039]},False),
("slabs",[D],"A low stone block with a lid and two lamps stands at (596, 1024) and (1452, 1024): nothing drawn. _ir6 is the lid of the east one, no opening.",{"box":[588,1012,604,1036]},False),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a,**({"meant":True} if m else {})) for i,f,t,a,m in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Phomiuna Aqueducts, map 27/3: cartographer, round r0

There were no remarks and no findings.

## Drawn
- Both halves: four halls, the corridors, the chambers at the wells, and what the game map leaves out: inner corridors, slab chambers, channel chambers and the two store corridors in the east. All as floor with straight built walls, no rooms.
- An opening of the door's true width at each door. The rows of small doors along the inner corridors are lamps and _ir6 is a lid: no opening.
- Wells and hatches as holes. In 3D there is floor below each well and below the hatches looked at.
- Channels with a line at each side and no floor in them.

## Moved or left out on purpose
- Store racks: each row is one plain shape joined to the hall wall, in place of the traced small boxes.
- Openings of _0r0, _0r1, _0ra and _0rb moved about 4 px into the chamber wall.
- Hatches drawn 8 px wide, 1 px more than their frame.
- Blind stubs outside the halls, pillars, wall ribs and crates in the corners: left out. The drops the check still lists are such crates.
- The alcoves of the west corridors stay (about 2 yalms deep), though the game map leaves them out.

## Unsure
- Whether the channels hold water: the brief lists it, the 3D view shows a dark stone bottom.
- Whether people can enter the two east corridors behind _0rc and _0rd. They end open at the edge of the data. If nobody can, their lines should be paler (F-03).
- Whether the racks should show at all, as the game map has none.
- The east side was drawn as the mirror of the west and checked against its traced lines.
""")
