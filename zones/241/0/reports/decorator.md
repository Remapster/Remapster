# Decorator, Windurst Woods, r1

No findings and no new remarks. The floorplan changed in two places; decor.svg and labels.json are as after r0.

- The banks round the Manustery are bare paper now. The gold building covers the stretch where the floor's edge has no line (manustery-bank), and the canal and the slope lines of Bomingo Round still meet the bank.
- The farm field's bank and rock have paler lines. The water, its edges and the stairs still fit them.

Unsure: the field is drawn as out of reach, and the arrow of farm-stairs-arrow starts there. The remark's tries show that nobody gets down the stairs, but not whether there is another way into the field. An editor can tell; it is in handoff.json (farm-field-tries).

# From r0, still so

Three remarks, no open findings.

- pond-green-water, kept: all water has the class rm-f-pond, rm-f-water is nowhere. Shapes and edges are as they were.
- auction-house-leader, done: the leader has its dot at (1262, 1606), runs straight to just above the name and crosses the terrace's south edge once, at (1270, 1636). The name has not moved. The line ends at about (1284, 1685), not 1690: compose keeps that gap above the text, and a bend at 1690 made the line double back.
- farm-stairs-arrow, done: a red one-way arrow at (1088, 759), pointing north, K 0.4. The tail is on the stairs, the head on the deck, clear of the round hut. Stairs and walls are as they were, and no line closes the top.

Also changed, without a remark: the dot of the Consulate's leader stood 4 px from the roof's line. It is now in the middle of the roof, at (820, 1254) (N-11). Its bend and the name have not moved.

Kept: F008, no palm at the mouth of the road east. F009, the arrow to Port Windurst runs level out of the road's end at y 1468. F019, the stables' pen has the paper colour. All other decor and labels are as in the last run.

What the checks still report, and why it stays:
- Leaders: Vashai's Residence crosses two lines, and the Weavers' Guild's leader meets its own branch. Both are in handoff.json.
- The Consulate's dot is 7.5 px off the data's room floor. It stands in the middle of the roof of the gold building as drawn, which is what people see.
- decor-check: the pen of the stables lies along its wall, as on the game map.

Unsure, still from the last run:
- The road to East Sarutabaruta ends going north-east. Its arrow points level east as on the game map, but starts at y 1257, where the game map has it at about y 1277.
- The arrow to Windurst Walls points north as on the game map, though the last piece of the road bends north-west.
- The Consulate's gold follows the game map and is larger than its room to the south-west.
- stops.geojson lists many other drops, mostly off hilltops and banks. They have no arrow, as in the last run, and I did not check them one by one.
