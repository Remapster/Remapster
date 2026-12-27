import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is close to done: the ways are open, the walls join, and shops, stairs and water sit where the data has them. One shape of the game map is missing, the solid strip along the south edge of the crossing, where water is drawn instead. The rest are blemishes: a missing court line at West Gate, a gap in a shore line, three line ends or bends, and a long leader."
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
f("decorator","H-7/b4",[936,944,1214,974],["water.north-channel"],"medium","missing","The solid strip along the south edge of the crossing is missing",
 "The game map draws a long narrow shape along the south side of the terrace, from about x 940 (round west end) to about x 1200, y 948 to 972, with the outline all round and land colour inside; the channel begins only south of it. The map shows plain water right up to the terrace wall. The data has something solid there too: a slab 16 yalms high at x 942 to 992, y 948 to 960, and a parapet along x 1010 to 1100 at y 958. Right would be a landmark shape with outline and paper colour along the wall, where the data has it, and as far as the game map draws it beyond that, with the water starting at its south side. Nobody walks there, so it is no floor. Also in: G-7, G-8, H-8, I-7."),
f("decorator","D-11/c4",[480,1366,582,1470],[],"low","missing","The edge of the small court outside West Gate is missing",
 "The game map draws a small court in front of the shut gate: its edge runs from the cliff line at about (492, 1436) to (518, 1463), on to (550, 1463) and up to the south-east tower at about (572, 1440). The map has only the outer outline of the bare ground, so the court and the rock south of it are one shape. Add that edge as an outline; the data has nothing there, so take its line from the game map. No floor is needed."),
f("decorator","I-5/c3",[1142,650,1164,672],["terrace-wall","water.west"],"low","correctness","terrace-wall stops 12 px short of the terrace corner",
 "terrace-wall starts at (1158, 666), but the corner of the terrace wall is at (1146, 666). Between them the water ends in a bare slanted edge with no shore line. On the game map the line goes straight on from the terrace's south wall. Start terrace-wall on the corner and let the water end along it."),
f("decorator","E-6/a3",[574,776,596,792],["inner-wall-nw"],"low","design","inner-wall-nw ends as a stub beside the tower",
 "The west end of inner-wall-nw at (580, 784) runs almost along the outline of metalworks-tower and stops square beside it, with a thin sliver between the two lines. On the game map the line goes on round the west end between tower and outer wall. End it inside the tower's outline at a clear angle, or carry it on round the west end."),
f("decorator","F-5/a3",[704,640,718,656],["pipe-bridge"],"low","design","A corner of pipe-bridge pokes out beside the round tower",
 "The north-east corner of pipe-bridge at (712, 648) lies just outside the circle of round-tower-1, so a small square corner shows at its foot. Start the pipe bridge farther north, under the tower, so that only its two sides come out of the circle."),
f("decorator","L-6/b4",[1504,790,1530,812],["building.metalworks"],"low","readability","The Metalworks leader bends on the outer wall",
 "The bend of the leader at (1516, 800) lies right on wall-6 (x 1515), so the leader seems to start at the wall. Put the bend about 15 px or more to one side of the wall, so that it crosses the wall in a straight piece. Its end inside the wall is fine."),
f("decorator","I-9/d2",[1047,1015,1440,1500],["shop.goldsmiths-guild"],"low","design","The leader of Goldsmiths' Guild crosses most of the town",
 "The leader crosses ledge-t0c0ed, stairs-gold-north, both sides of the channel, ledge-t2fd9a, stairs-galkan-east and the street edge, where N-11 allows one line besides its own building and the edges of water. The handoff goldsmiths-leader gives the crowded middle as the reason, but the shop stands on the north channel: a leader that leaves it to the north-east crosses only its own outline, the channel's edges and plain land. Try a name on the free land north of the east terrace, for instance right of x 1620 between the grid lines at y 960 and 1088, with the leader clear of wall-26 and of the lower Residential Area. If that turns out worse to read, say so and keep this one. Also in: H-8, I-8, I-10, J-11."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 87/0, Bastok Markets [S]

All 90 cells looked at. 7 findings, all for the decorator: 1 medium, 6 low.

## What I am unsure of

- **Kulatz Bridge**: the brief says nobody reaches it, the cartographer drew it as open. I agree with the cartographer: homepoint_1 stands on it and the heights show a way down from the square. I judged this from the pictures and did not test it in the game.
- **The strip south of the crossing** (the medium finding): the data has only parts of it, a slab and a parapet. The rest of its length rests on the game map, and a shop symbol there hides its middle.
- **Goldsmiths' Guild**: I have not tried the route I suggest for its leader. The space beside the lower Residential Area is narrow.
- **Tents**: in this zone the game map still shows houses where the data has tents. The decorator drew the tents in gold, and I left that as it is.
- **Gold Street** has the smallest label type and is faint. I found no room for a larger one.

## Checks that flag something I did not raise

- Doors _2f3 and _2f4 have no line: they lie inside the gold auction house.
- The drops listed beside walked floor that I went through are roof and wall edges of shops, tents and the auction house. I did not follow up every line of the list.
- The loose ends are ends of low walls and ledges beside openings, as in the texture.
- The two narrow gaps at the crane decks are true to the data.
""")
