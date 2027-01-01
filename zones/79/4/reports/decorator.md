# Decorator, map 79/4, round r1

The floorplan changed in the hollow: the inner hill (wall-8) and the south-east wall (wall-7) follow the hedges now, ledge-3 and ledge-6 each run from the outer wall to the inner hill, and ledge-18 is new. No finding or new remark for the decorator. decor.svg and labels.json are unchanged.

- Both arrows still stand right: one-way-2 crosses ledge-6 at (962, 968), one-way-1 crosses ledge-3 at (1058, 984), each with floor free on both sides. They are now the only sign of the round trip through the north half.
- The bushes still keep clear of walls and floor. The land freed on the inner hill and in the south-east stays bare: no bush was added.

What follows is from r0.

No open findings. This round changed nothing in decor.svg or labels.json: the files from master already hold what h8-north-drop-arrow and bushes-not-hills ask for; for hills-stay see below. The preview was made and checked again.

**h8-north-drop-arrow: kept as it is.** one-way-2 crosses ledge-6 at (962, 968) and points south, size 0.4, from the way in the north down into the hollow. In the preview it has floor free on both sides. stops.geojson has a drop there too, 2.1 yalm down to the south-west. The remark goes before what F004 says of ledge-6.

**F004, settled earlier:** one-way-1 on ledge-3 at (1058, 984), pointing north, is unchanged.

**bushes-not-hills: done.** All 23 hills are out. In their place stand 49 bushes in 17 clumps of two to four that overlap, where the game map draws its clusters. They were fitted by the outline of their leaves, clear of walls, floor, dashed ways, water, names and the exit's arrow. Each is 90 to 106 % of the stencil's size.

**hills-stay: not followed, an editor should confirm.** It gives hill-13 and hill-14 exact places, and bushes-not-hills takes out every hill. Both are of 2026-12-29. hills-stay is by Akaden, an editor; bushes-not-hills is by Bev, whose remarks rank below an editor's, but it quotes Akaden that this zone gets the bushes of Wajaom Woodlands and Bhaflau Thickets. The run of 2026-12-30 followed the bushes, and this run leaves the finished map so. Two clumps stand near the places of the two hills, at about (1201, 1026) and (1167, 1045).

**On the map:** the sea round Hediva Isle and Azouph Isle with the bay and two small inlets in the west; the pond in the hollow with its edge; the bushes, all on Hediva Isle, as on the game map. Labels: Hediva Isle, Azouph Isle, and the exit Alzadaal Undersea Ruins.

**Not at the game map's place**
- Clumps that would stand on the floor of the north or east basin, or on the hollow's line, stand beside it. The game map's cluster at about (1171, 957) lies on the east basin's floor and has no clump of its own.
- Hediva Isle is printed half over the coast; here it stands wholly beside the isle, on the sea.
- The exit's arrow starts at the south end of the way past the exit; its name is in the sea south of the isle. `svgq.py labels` reports it as over water: this is meant.

**Unsure**
- Whether hill-13 and hill-14 should stay hills after all (handoff hills-stay-or-bushes).
- Where the land is narrow only the smallest bush, bush-3, fits, so some clumps have no mix of the three.
- Whether the two small inlets at the west edge are water: the game map is faint there. The short coast line at (64, 599) to (86, 606) is a guess.
- The water of the bay and the middle inlet runs through the frame to the map's edge at full colour, where the open sea fades. compose does that.
- stops.geojson marks a way back (`way_back`) for both drops; for ledge-6 the remark says it is about 500 yalms, round by the north. The drop itself was measured in the data, not tried in the game.
