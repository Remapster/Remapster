import json
new=[
{"map":"161/1","role":"cartographer","cell":"F-8/a2","box":[694,976,740,1008],"ids":["wall-t26cf2"],"severity":"medium","category":"wrong",
 "title":"wall-t26cf2 closes the middle passage that map 161/2 shows open",
 "text":"The middle way between the two outer ones ends here at a solid wall (x 730, y 979 to 1005). On 161/2 the same way comes out open between two short wall pieces (floor to px 1174, which is 726 here) and fades out eastwards, so a player coming from there meets a wall. The walkable floor of this map runs on under the line to px 727, where that of 161/2 begins, both at 24 yalms, and passages.json has a floor passage 6 yalms wide at (726, 992). In 3D (mg view 161 1 --at 742,992 --yaw 270 --of zone) a barred gate stands there between two pillars; the traced line follows its bars. The game map draws the same thin line across all three ways, and the two outer ones are already open here. A gate is an opening like any other (R-07), and a passage is open on both maps (E-01). Right would be: the wall open between y 986 and 998, its pieces on both sides kept (979 to 986 and 998 to 1005), as on 161/2, and a short piece of the way's floor past it to the west in context, at least 32 px, which fades out like the outer two (E-03). If the data shows that this gate never opens, say so in the reply: then 161/2 is the map to change."},
{"map":"161/16","role":"cartographer","cell":"H-8/a1","box":[914,914,1070,1070],
 "ids":["floor-1","wall-1","wall-2","wall-3"]+[f"ledge-{i}" for i in range(1,9)],"severity":"medium","category":"design",
 "title":"The hall is drawn as a natural cave, the same stone on the other maps as built",
 "text":"This map has natural ground with the darker edge and uneven walls (rm-f-floor_field, rm-s-wall). 161/1, 161/2 and 161/15 draw the same castle with laid floor and straight walls (rm-f-floor_built, rm-s-wall_built). The texture here is the same dark veined stone as on 161/15 right above, the hall is an exact square with straight, right-angled ledges, and in 3D it has the same walls with the gold pattern at the foot and the same pillars. The game map draws it with straight lines too. A player who drops through the hole of 161/15 seems to land in another kind of place. Lines and floor follow the ground (W-02, F-01), and the maps of a zone look as if one hand drew them. Right would be: floor-1 as laid floor and the listed walls and ledges as built ones, at the same positions. The outline of the hole on 161/15 (wall-47) is really ragged and stays as it is. Also in: G-7, H-7, G-8."},
{"map":"161/2","role":"decorator","cell":"I-5","box":[1154,678,1182,1310],
 "ids":["castle-wall-n","castle-wall-s"],"severity":"low","category":"design",
 "title":"The castle's outer wall is drawn otherwise than on 161/1",
 "text":"The long north-south wall at the passage is on both maps. On 161/1 (wall-2 and wall-3 there) it is a built wall, 3 px, and its far ends taper to a point. Here it is a landmark outline, 2.5 px, cut off square at y 682 and y 1306. The game map lets both ends fade out here as well. One thing has one drawing on all maps of a zone (Z-01), and a wall line that ends in the open tapers. Right would be the same line as on 161/1, with tapered ends; its length may stay, as each game map has its own."}]
json.dump({"format":"remapster-review-delta/1","summary":"The four maps fit together well: names, stairs and heights agree, the outer ways between 161/1 and 161/2 and the stairs between 161/2 and 161/15 line up and are open on both, and the holes lie over the floor below. Two things do not fit: the middle way between 161/1 and 161/2 is closed on 161/1 only, and 161/16 is drawn as a natural cave though it is the same built stone. The outer wall of the castle differs slightly between 161/1 and 161/2.","new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, zone 161

Three findings: two medium (161/1 and 161/16, cartographer), one low (161/2, decorator).

## What I am unsure of

- **The middle gate between 161/1 and 161/2.** The walkable floor runs through it and passages.json lists it, but bars stand there in 3D, and `doors.md` does not list it as a door. I took it for a gate that opens. If it never does, 161/1 is right and the middle way on 161/2 should be closed instead.
- **161/16, built or natural.** The stone, the walls and the square shape are those of the other three maps, so I ask for built. The stone looks rough everywhere in this castle; if the editors want it natural, that would go for all four maps.

## Looked at and left

- The holes in the four towers of 161/2 lie over the rotundas of 161/15, and the hole in the middle of 161/15 over the middle of 161/16.
- 161/16 has no walked way back up in the data. The four round pads there may be warps; signs for warps are not built yet.
- The side rooms of 161/1 and 161/2 are not on the game map. They are walkable floor, so they stay.
""")
