import json
C="cartographer";R="reviewer"
h=[
("layers",[C,R],"Two layers. street: streets, squares, passages and the ground storeys of the rooms. upper: the timber balconies, the bridges and the upper storeys of the rooms; the street seen below them there is only background. Trees and stall awnings stand on upper only.",None),
("house-storeys",[C,R],"The houses 330 to 333 and 336 to 344 hold two storeys, each with its own door: the lower one shows on street, the upper one on upper. The stairs inside are shared between the two pictures, so neither shows the whole stair.",None),
("tanners-rooms",[C,R],"Sub-area 326 (lower) shows on street, 327 (upper) on upper. For the one outline of note tanners-one-room take the union of the two. On street a triangular piece of the lower room's stair stands apart at about (133,263): it belongs to the room.",{"box":[127,248,152,277]}),
("balcony-passages",[C,R],"Two walled passages at balcony height join balconies: (141-150, 205-217) at 8.85, and the loop (166-189, 199-227) at up to 12.85. On street their ends look cut off where the balcony or bridge they lead to was removed; on upper they join. The bridges over the lane are at (179-186, 208-211) and (177-184, 217-225).",{"box":[141,198,190,228]}),
("tavern-porch",[C],"The Lion Springs Tavern (329) has a small balcony at 5.85 over its entrance. On street the porch under it has ragged holes at about (358,190) and (370,180): the ground there is a trimming edge, not a wall.",{"sub_area":329}),
("awnings",[C,R],"The tops of the small roofs over the balcony doors, and over both ends of the Tanners' balcony, count as walkable in the data but are roofs: they are marked as no floor. Draw nothing for them.",None),
("removed-from-street",[R],"Shapes the game's map draws that street does not show: the balcony edges (they are on upper, since they hide street and doors), and the awnings of the four market stalls near (232,272) and (344,272), which hide the street (they are on upper too).",None),
("auction-block",[C,R],"The game's map draws the auction house as a filled block between the two curved passages. The model has no floor there, only its front and a few posts, so the pictures are empty there.",{"box":[258,303,319,322]}),
("castle-view",[R],"The far view of the castle at the top of the map was removed: nobody walks there and the game's map does not draw it.",{"box":[230,0,345,160]}),
("stable-floor",[C],"Under the stable room (328) the zone has a second floor at -1.9, about 13 square units. The room's own floor covers it: draw the room only.",{"sub_area":328}),
("loose-walls",[C],"Walls standing apart from any floor: the long diagonal and the bar at (216-250, 228-252). On upper, lines also follow the roofs of the two curved roads past the exits (165-203 and 373-412, 306-326); take the roads' edges from street.",None)]
o=[]
for i,f,t,a in h:
    d={"id":i,"for":f,"text":t}
    if a:d["applies_to"]=a
    o.append(d)
json.dump(o,open("out/handoff.json","w"),indent=1)
