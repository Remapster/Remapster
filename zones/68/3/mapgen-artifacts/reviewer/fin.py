import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The tunnels, chambers and ledges follow the data, and every exit and passage is open. What the map adds to the game map (the shrine, the columns, the pond, the north-east and south-east tunnels) is right in 3D. The middle way to Wajaom Woodlands runs up against the round chamber and its arrow starts beside it, and the halo of the red arrows washes out the walls and ledges under them."
d['coverage']['G-8']+="; the drops listed at 808,993 and 856,983 are banks of 1.1 to 1.2 yalm at the tunnel's edge"
d['coverage']['G-10']+="; the drops listed without a line are a fallen trunk, roots and low mounds, seen in 3D"
d['coverage']['H-6']+="; the drop at 1034,785 is a rock 1.6 yalm long"
d['coverage']['K-8']+="; the drop at 1371,996 is a bank of 1.2 yalm along the wall, not across the way"
d['new']=[
{"role":"cartographer","cell":"G-7/d4","box":[916,912,940,962],"ids":["floor-5"],"severity":"medium","category":"readability",
 "title":"The way to Wajaom Woodlands runs up against the round chamber",
 "text":"floor-5, the way past the exit at (928,960), goes straight north and ends at y 928. The wall of the round chamber passes about 9 px above it, so the road seems to lead into the chamber, which it does not join. The game map shows no such thing: there this way turns aside and ends in the open. Bend floor-5 to one side, as floor-4 does at the exit at (928,768). East fits best, because the shared name Wajaom Woodlands lies there: for instance up to about y 940 and then east, at least 32 px long in all (E-02), clear of the chamber's wall above and of the tunnel below. Its open end then points into empty land. The arrow is a finding of its own for the decorator."},
{"role":"decorator","cell":"G-7/d4","box":[934,756,1030,950],"ids":["exit.zone_line:z1wi","exit.zone_line:z1wc"],"severity":"low","category":"design",
 "title":"Two exit arrows start beside their road, not at its end",
 "text":"E-05: the arrow of an exit starts where the drawn road ends. exit.zone_line:z1wi starts at about (942,943), to the right of the east wall of floor-5 and 15 px below its open end at y 928, so it seems to come out of the wall. exit.zone_line:z1wc starts at about (968,773), some 13 px under the open end of floor-4 at (968,760). Start each one just past the middle of its road's open end and let it point at the shared name from there. floor-5 is to be bent by the cartographer in this round: place the arrow of z1wi by its new end. The shared name itself is fine where it is. Also in: H-6, H-7."},
{"role":"compose","cell":"H-9/d2","box":[1040,1096,1072,1156],"ids":["one-way.crossing","one-way.north","one-way.east","one-way.hall"],"severity":"medium","category":"readability",
 "title":"The light border of the red arrows washes out walls and ledges",
 "text":"The light border of the stencil rm-one-way lies over the wall lines and lightens them to a pale grey-brown. L-06 says that a halo takes away fills but no line. In these tunnels, about 12 to 16 px wide, it fades both walls for most of the arrow's length and also the ledge that the arrow is there to explain: ledge-1 at one-way.crossing, ledge-2 at one-way.north, ledge-t1541d at one-way.east, ledge-t7a2a1 at one-way.hall. Right would be the border under the wall lines, so that they stay full ink. For the editors to decide as well: the stencil is 112 px long and its head about 21 px wide, wider than the tunnels, so at three of the four places the head covers both walls and cannot have the room round it that E-09 asks for. A smaller size for narrow ways would solve that; the decorator may not scale it (L-06). Also in: G-5, G-6, H-6, H-8, J-8, K-8."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 68/3 (Aydeewa Subterrane)

All 26 cells were looked at. Three findings: one medium for the cartographer, one low for the decorator, one medium for compose, which goes to the editors.

## What I am unsure of

- **The one-way drops.** Seen in 3D, three of the four banks (at the crossing, in the north and in the east) stand about as high as the camera or higher, and look too steep to walk up. The one at the round hall I judged by its height only. None is tested in the game. If people can get up one, its red arrow has to go.
- **The size of the red arrow.** The style guide keeps a stencil in its own size, but this one is wider than the tunnels here. The editors have to decide whether narrow ways get a smaller one.
- **The middle way to Wajaom Woodlands.** The game map's arrow there points west; the drawn one points east, to the shared name. I ask for a bend to the east because of the name. A bend to the west would be nearer to the game map, but leads away from the name.
- **Shallow water in the great chamber.** In 3D the dark hollows beside the shrine look like shallow water. They are left out, as the game map shows plain ground there. I agree, but an editor may want them.
- **The shrine's tower.** The game map does not have it. Its straight back is where the data stops, not a wall of its own.
""")
