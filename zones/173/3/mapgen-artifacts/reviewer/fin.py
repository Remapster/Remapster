import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map reads well: both tunnels, the three chambers, the pits and the four open ends agree with the heights, the texture and the game's map, and no wall crosses a way. Two rock columns that stand in the tunnels are drawn as open floor. Apart from that there are only pale slivers beside the pit fills."
d['coverage']['J-7']="two pits against the walls, way between them open; the rock column at a2 is not drawn; slivers of floor beside the pit fills"
d['coverage']['J-8']="two pits, way between them open; slivers beside the fills; the rock column at d3 is not drawn; ledge-5 is a real shelf front, open ends fine"
d['new']=[
{"agent":"cartographer","cell":"J-7/a2","box":[1236,871,1248,883],"ids":["floor-1","wall-t67aab"],"severity":"med","category":"missing",
"title":"Rock column in the upper tunnel is drawn as open floor",
"text":"A rock column stands free in the upper tunnel at about (1241,877) and the map shows plain floor there. The walkable floor has a hole round it, x 1237 to 1246 and y 872 to 882; the height rises from about 6 to over 10 yalm; the texture shows the hollow of the cut column, and in 3D (mg view from 1245,905, yaw 355) it goes up to the ceiling. Right: a small closed uneven outline (rm-s-wall) round that hole, about 9 by 10 px, with no floor inside, and the way open on both sides of it. A second, thinner column stands in the lower tunnel at the west end of ledge-5, about x 1315 to 1322, y 1039 to 1048 (texture hollow at (1318,1043), heights near 9 yalm round it over a footing at about 7). The walkable data runs over this one, but the texture, the heights and 3D (from 1322,1022, yaw 189) show it: give it a small closed outline too, clear of ledge-5 or with ledge-5 ending on it. The game's map draws neither. Also in: J-8."},
{"agent":"decorator","cell":"J-7/c2","box":[1254,855,1306,1064],"ids":["pit-1","pit-2","pit-3","pit-4"],"severity":"low","category":"design",
"title":"Pale slivers between the pit fills and their edges",
"text":"The dark fills stop 1 to 2 px short of the ledge lines, and where the drawn line sways outward a thin pale strip of floor shows between the two: on the east side of pit-1 near (1291,884), of pit-2 near (1280,916) and of pit-4 near (1287,1048), and more faintly on the west side of pit-3 near (1280,1006) and the south side of pit-4 near (1276,1059). Right: bring each fill out to the middle of its line, using the points of ledge-1 to ledge-4 and of the tunnel wall, as the pools already do with their shore lines. Also in: J-8."}]
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 173/3

What I am unsure of:

- The second rock column, at (1318,1043) in the lower tunnel: the texture, heights and 3D show it, but the walkable data runs over it. The first one, at (1241,877), is a hole in the walkable data too.
- The game's map draws neither column. They are raised because the floor is not open there.
- Where the four open ends lead: no file here says, so the map has no exit labels.

Reports looked at and found fine:

- lint: the free ends of ledge-5 and ledge-6 are the ends of shelf fronts that run out into sloping rock.
- reach: the upper and the lower tunnel do not meet on this map, and the brief lists no exits.
- doors: _4t1 is a small clam that stands free on the floor.
- drops: apart from the columns, the lines I looked at are coral strands, sloping rock at the walls and burrow mouths.
""")
