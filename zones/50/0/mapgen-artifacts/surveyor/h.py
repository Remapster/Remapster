import json
C,D,R="cartographer","decorator","reviewer"
def e(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
H=[
e("two-trims",[C,R],"street shows the streets, squares, terraces and every room, and the ways that run under the upper walk. upper shows the upper walk at height 6 whole, with the arch bars and halls that lie over those ways. Take the walk's edge over a street from upper, and the street under it from street."),
e("shop-floor-is-main",[C,R],"The three open shops (rooms 565, 567 and 568) stand on the zone's own floor at height 6. The room data there holds only stall tops and furniture. Both trims show the whole shop floor with the cloth tops removed; draw each shop by that floor, not by the room's box."),
e("roof-slabs",[C,R],"The slabs at height 12.7 over the entrance halls at (177,208), (208,177), (336,366) and (366,336) are roofs behind the facades, marked as not floor. The brief lists them as P10 to P13 and P50 to P53: do not draw them. The hall floor under them at height 6 is real and shows in upper."),
e("lean-to-roofs",[C,R],"Pieces P38 and P54 of the brief are wooden lean-to roofs over crates, not bridges: do not draw them."),
e("low-ways-under-halls",[C],"The low way at height 0 from the south-east block runs on under the hall and into the shop's floor area, south to (336,378) and east to (377,336). It shows in street; the shop floor over it is in upper.",[325,325,390,390]),
e("ferry-link-bare",[C,R],"Between each pier and its ferry cabin the data has floor but the game draws nothing: 23.9 square map units at (262,393) and 23.8 at (282,151). No trim can show it. Take its shape from the walkable floor.") ,
e("ferry-cabins",[C,R],"Rooms 569 and 570 are the wooden ferry cabins off the two piers, shown open in street. They have a door and count as rooms in the data. If they are judged to be ships at a quay, they are landmarks and no floor."),
e("gold-buildings",[C,D,R],"The small solid buildings on the squares, which the game map fills with gold, leave white holes in street, as they have no floor inside. The roofs of the two ferry offices at (264,352) and (280,192) show in upper; those in the north-west, south-west and south-east blocks are removed in both trims."),
e("removed-shapes",[R],"Shapes the game map draws that the trims remove: the arch tops of the gates (they hang over streets), the gold portals on the Way of the Devout at (336,250), (364,250) and (363,292), and the towers and small gold buildings. No floor lies on them. The fountain's top and the stall roofs are cut in street and stand in upper."),
e("colosseum-hall-left-out",[C,R],"The hall and shop at (403,322) to (428,350), room 566, are left out of the target by the remark colosseum-own-map. The game map does not draw them here, and they still show in the pictures: do not draw them. The building at (370,322) to (387,350) belongs to this map.",[400,318,430,354]),
e("far-scenery",[C],"The cliffs, the two walls in the sea at the north and south edge and the straight edges of the water are far scenery. Their wall lines are not part of the town."),
]
json.dump(H,open("out/handoff.json","w"),indent=1)
