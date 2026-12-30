# Decorator, map 79/4, round r1

**F004: fixed.** A small red arrow, one-way-1, crosses ledge-3 at (1058, 984) and points north, down to the lower floor. Nothing else changed in r1; what follows is from r0.

Two remarks, bushes-not-hills and hills-stay, and no open findings. The decor of the last run was the start. Only the hills changed; water, pond, coast line and labels are the same.

**bushes-not-hills: done.** All 23 hills are out. In their place stand 49 bushes in 17 clumps of two to four that overlap, where the game map draws its clusters. They were fitted by the outline of their leaves, clear of walls, floor, dashed ways, water, names and the exit's arrow. Each is 90 to 106 % of the stencil's size.

**hills-stay: no longer followed to the letter.** It gives hill-13 and hill-14 exact places, and bushes-not-hills takes out every hill. The later wish counts here: bushes-not-hills quotes Akaden that this zone gets bushes, the ticket says the same, and hills-stay was meant to keep the correction of the ledge from changing the rest. Two clumps stand near the places of the two hills, at about (1201, 1026) and (1167, 1045).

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
- Of the inner ledges only ledge-3 has a one-way arrow. ledge-6 is a drop in the data too, but has none: people walk round its open end close by (F004).
