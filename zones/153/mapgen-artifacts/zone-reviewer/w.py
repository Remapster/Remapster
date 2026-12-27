import json
new=[
{"map":"153/2","role":"cartographer","cell":"H-8","box":[974,975,1076,1074],"ids":["floor-4"],"severity":"medium","category":"missing",
 "title":"The great tree's trunk has no outline, though both trees on map 1 have one",
 "text":"The same giant tree stands on islands of 153/1 and here. On 153/1 its trunk is a closed natural outline with paper inside (wall-tbf8e8, wall-t989cc), and the tree symbol stands in it. Here the island floor-4 is open floor right under the symbol great-tree, as if people could walk through the middle. In 3D (mg view 153 2 --at 1024,1220 --yaw 0 --pitch -5 --height 34) a trunk stands there that fills most of the island. The traced lines have parts of its foot: wall-t6e6ae, wall-tb7771 and wall-t6b1d1 in walls.svg, together about x 994 to 1059, y 995 to 1058. Right is one closed rm-s-wall round the trunk along those lines, joined where they leave gaps, with the floor taken out inside and the strip of floor round it kept, as on 153/1 (Z-01). It is a trunk, so no hole or pit mark. The tree symbol stays."},
{"map":"153/3","role":"cartographer","cell":"G-4","box":[736,480,945,1200],"ids":[],"severity":"medium","category":"missing",
 "title":"The raised mounds at the walls have no ledge, though the same mounds on map 1 have one",
 "text":"The halls of 153/1 and 153/3 are built of the same pieces. On 153/1 each round mound at the wall has a line along its steep side (ledge-2, ledge-3, ledge-4, ledge-5 and others there) that tapers out where the ground becomes walkable. Here four such mounds have none and read as flat floor. Measured heights: in G-4 the floor is at -5.3 at (902,548) and -8.5 at (902,554), the same values as at ledge-2 of 153/1, 384 px further west. Also in: F-7 (-5.5 at 804,905 to -8.7 at 812,905), G-7 (-5.4 at 858,890 to -8.4 at 854,890), G-9 (-5.4 at 931,1160 to -8.6 at 939,1160). That is a drop of about 3 yalms within a few px, well over the 1 yalm of W-05. Right is one ledge along the steep edge of each mound, from the wall round to where the slope can be walked, as on 153/1. In G-4 it runs about (940,506), (934,530), (924,544), (909,551), (891,551), (880,546), which is ledge-2 moved 384 px east. The mounds in F-7, G-7 and G-9 are turned, so take their edges from the height map."},
{"map":"153/3","role":"cartographer","cell":"G-4","box":[736,480,925,1155],"ids":["ledge-t9922f","ledge-tfa5e9","ledge-tb0ebe","ledge-7"],"severity":"low","category":"design",
 "title":"The bank beside each mound is a closed strip here and a single wall on map 1",
 "text":"Beside each mound a steep bank climbs to the rock. 153/1 puts one wall along its foot and draws no floor behind it, such as wall-7 at (463,520) to (508,486). Here the same bank has a line at its foot and the wall behind it, so it looks like a small closed cell of floor nobody can enter. Also in: F-7 (ledge-tfa5e9), G-7 (ledge-tb0ebe), G-9 (ledge-7). To match 153/1 (Z-01, W-07), let the wall follow the line at the foot in these four places and take out the floor behind it."},
{"map":"153/2","role":"decorator","cell":"H-8","box":[750,750,1299,1411],"ids":["shore.northwest","shore.southwest","shore.southeast","shore.northeast","shore.island"],"severity":"low","category":"design",
 "title":"The pond's edge is thinner and more angular than on map 1",
 "text":"On 153/1 the pond edges (edge.west-pool, edge.south-pool) are soft curves and show at their full width. Here the edge is made of straight pieces with corners and shows clearly thinner, though the class is the same. The edges of 153/1 are on the layer decorations, these are on water; that may be why. Right is the edge as on 153/1: curved, and as wide (Z-01, S-04). The pond's fill should follow the same curve."},
{"map":"153/3","role":"decorator","cell":"G-5","box":[613,583,1038,1440],"ids":["shore-stream-east","shore-stream-south","shore-stream-west","shore-stream-mouth","shore-pond-north","shore-pond-south","shore-pond-island"],"severity":"low","category":"design",
 "title":"The pond edges are thinner and more angular than on map 1",
 "text":"The stream here is the same piece as the pools of 153/1, but its edge is made of straight pieces with corners and shows clearly thinner than edge.west-pool and edge.south-pool there. Also in: E-10, F-10, E-11, F-11 (the west pond). The edges of 153/1 are on the layer decorations, these are on water; that may be why. Right is the edge as on 153/1: curved, and as wide (Z-01, S-04). The fills should follow the same curves."}]
json.dump({"format":"remapster-review-delta/1","summary":"The four maps fit together: all six passages are open on both sides and line up, the names agree, and no floor is missing or drawn on two maps. What differs is the drawing of things the maps share: map 2 lacks the trunk outline and map 3 the mound ledges that map 1 has, and the pond edges look like two hands.","new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, zone 153

All four maps were looked at whole beside the game map. The three passages 1-2, the two 2-3 and the one 3-4 were followed from both sides. They are open and line up.

Five findings: two medium (cartographer, 153/2 and 153/3), three low (cartographer 153/3, decorator 153/2 and 153/3).

## What I am unsure of

- **The trunk on 153/2.** The traced lines give only parts of its foot, so its exact outline is an estimate. The strip of floor round it may be narrow in places.
- **The mounds on 153/3.** I measured the steep edge at one spot or more on each. Where each ledge should taper out was not measured, except that the one in G-4 matches 153/1.
- **The banks beside the mounds.** Either way of drawing them could be right by the style guide. I took 153/1 as the model because it is simpler.
- **The pond edges.** That the layer makes them thinner is a guess from the files; the difference in width is seen on the pictures.

## Looked wrong, but is right

- The island in the north chamber of 153/3 has no tree, unlike those of 153/1 and 153/2. In 3D no tree stands there.
- Cloister of Storms is named on both 153/2 and 153/3. The exit data has an exit to it on each.
""")
