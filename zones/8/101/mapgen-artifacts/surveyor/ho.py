import json
c,r,d="cartographer","reviewer","decorator"
H=[
("rock-arch",[c,r,d],"A natural rock arch spans the northern arena, 9 to 20 yalms over the floor. Its legs stand on the arena's rim at north, west and east and on the hillock in the south-east. The trim cuts it, as people walk under it; nobody can walk on it. The view with no trim shows its shape. It is the arena's landmark; whether to hint at it over the floor is open.",{"box":[197,131,242,181]}),
("arch-cut-edges",[c,r],"White slivers and straight edges in the pictures at the arena's north rim, at its west and east side and in the hillock at (227,177) are where the arch and the rock beside it were cut: solid rock, no hole. Straight edges of the land beside both tunnel mouths are from the cut too, no walls.",{"box":[196,131,242,181]}),
("tunnels",[c,r,d],"Both ways out of the hollows are real rock tunnels, their roofs cut: south-west from (182,295) to its end at (156,305); south-east from (323,295) to its end at (364,395), falling from about -8 to -31 yalms. The far mountains stood over the second. The data has no exit at either end; the south-west tube is open at its end.",{"box":[321,293,370,397]}),
("buried-shelf",[c,r],"The floor data has long straight strips west and north (u 172 to 188, v 114 to 191, and v 114 to 131) and east (u 252 to 261, v 162 to 187) of the arena. They are the cliff mesh inside solid rock, up to 17 yalms under its surface, with no way in: marked as not floor. Draw no floor there; the small ledges beside them (u 173 to 180 and 261 to 268) are out of reach as well.",{"box":[172,114,268,191]}),
("gates",[c,d,r],"The two thin black webs at (171,238) and (268,246) are the doors _084 and _085 of the brief, across the necks between the northern arena and the two southern hollows. They lie over the floor and hide next to nothing, so they stay in the picture. The floor runs through under them; they are no walls.",{"box":[163,231,278,253]}),
("giant-plants",[d,r],"Twelve giant plants with broad leaves are dropped, since they hide floor. They stand in five groups, at about (202,278), (209,301), (224,290), (317,260) and (321,274). They are landmarks of the two southern hollows.",{"box":[196,254,325,309]}),
("bones",[d],"Fossil skeletons lie on the ground: in the arena at (203,146), (215,139) and (234,150), and in the hollows at (203,289) and (218,316) and beside (248,227) and (312,287). They stay in the picture.",{"box":[195,137,316,321]}),
("far-mountains",[r,d],"The three ranges of far mountains round the gully are dropped: scenery out of reach. Nothing else of the trimmed map is left out but the arch, the tunnel roofs and the giant plants.",{"box":[33,2,472,439]}),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a) for i,f,t,a in H],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 8/101 Boneyard Gully, r0

There was no feedback, no finding and no game map to compare with.

## The trim

One trim, `ground`. The upper-level pieces in the data are leaf tops and rock faces, so one version shows all floor. The cover passes: 99.7 % of the floor shows.

- Dropped: the far mountains (two lay over the south-east tunnel) and twelve giant plants.
- Cut: the roofs of both tunnels, and the rock arch over the northern arena.
- Marked as not floor: the leaf tops of the plants, and a shelf of the cliff mesh that lies inside solid rock west, north and east of the arena. Heights over the points probed and pictures from the ground show rock over it and no way in.

The wall lines use the defaults. A lower `waist_yalm` (0.6) gave no more lines, so it was not saved.

## Unsure

- The rock arch is the arena's landmark, and the trim has to remove it. Whether the map should hint at it is for the reviewer.
- The buried shelf is 1061 square map units of floor taken out of the count. The data's own walker calls most of it out of reach, but the cover lists it as reached.
- Neither tunnel has an exit in the data. Whether their ends are drawn open or closed is not settled here.
""")
