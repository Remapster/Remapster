import json
json.dump({"format":"remapster-review-delta/1",
"summary":"Both mended places of the west plain are on the map and match the original. One line is hidden: the dark ground ways-west lies over ledge-5 in F-8, where the original leaves it visible. The rest of the map is as it was approved.",
"remarks":{
"cartographer:ticket-2026-12-31":"followed: wall-682 is a closed rock of its own, and wall-627 meets the plain's edge in one point on each side",
"decorator:ticket-2026-12-31":"followed: ways-west reaches the new lines at both places, with no pale patch and no wall covered there"},
"coverage":{
"S1":"both mended places match the original; the dark ground reaches the lines. ledge-5 at (756,1031) is hidden by ways-west, raised",
"S2":"outline, rocks and the tunnel mouth at F-6 are clean, the ways dark up to the walls",
"S3":"wall-t97330.1 runs clean to the tunnel mouth; ledge-5 shows in the ids only, raised with S1",
"S4":"the short tunnel at G-6 and the north tunnel at H-7 end closed, nothing drawn behind them, as their exits are gone",
"S5":"west half of the Tor and the maze beside it: hills closed, gas marks across their gaps, the changed bulges follow the heights",
"S6":"north edge of the east plain is clean; the Tor's leader crosses walls as on the original",
"S7":"east half of the Tor with its ledges, the maze and the boulders at (1470,1124) closed; nothing wrong seen",
"S8":"south-west maze clean, all hills closed; the leader of Kabhukka's Claws is the original's",
"S9":"the tunnel at G-10 ends closed at y 1257; the name Buburimu Peninsula is the Maw's, small and pale, clear of all lines",
"S10":"wall-571 and wall-712 as in the last run; gas-12 touches wall-712 but shuts its gap as meant",
"S11":"south maze clean, hills closed, gas-7 across its gap",
"S12":"wall-715 stands free with ground all round; the way at (1419,1193) that reach calls closed is narrow but open, about 3 px clear between its lines, as on the original; wall-518 follows the foot of the hill in the heights",
"whole":"same plains, chasm, tunnels and hills as the original; only the three exits with their names and arrows are gone and the Maw's name is new. No road, water or building of this zone is left out"},
"new":[{"role":"decorator","cell":"F-8/b3","box":[753,1025,759,1037],"ids":["ways-west","ledge-5"],"severity":"medium","category":"missing",
"title":"ways-west hides the ledge line ledge-5",
"text":"ledge-5 is in drawing.svg, from (755,1027) to (756,1035), and joins the rocks wall-639 and wall-636. On the finished map ways-west lies over it, so the gap between the two rocks looks like an open way. Your handoff ledge-5-hidden says the approved original has the same overlap. It does not: in original.svg its ways-west leaves a gap along the line, and the line shows at full strength. The heights of 215/0 call for it too: along y 1032 the ground rises from 8.9 yalm at x 755 to 10.9 at x 756.5, along y 1034 from 8.9 at x 754.5 to 11.2 at x 756, with a sharp edge, which is more than the 1 yalm people can walk up (W-05). Right looks like this: ways-west has a gap along ledge-5 as wide as its composed line, from wall-639 to wall-636, and reaches the line from both sides, so that no pale strip shows. The cartographer's line stays as it is."}],
"changes":[
{"id":"F004","status":"fixed","why":"Compared with the original at zoom 16 and 12: wall-682 is a small closed rock with the gap west of it open, wall-t43ee9.1 runs on in one line, and wall-627 meets wall-t97330.1 in (767,969) and wall-t97330 in (757,973) with no stub."},
{"id":"F005","status":"fixed","why":"ways-west goes all round wall-682 and fills the gap west of it, and runs up to wall-627 and the plain's edge as far as the tunnel mouth at (808,962). No pale patch and no covered wall there."}]},
open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 215/0 (regeneration ticket of 2026-12-31)

Both places the ticket names are right now and match the original 7/0: the rock at E-8 (638,1025) stands on its own, and the hill at F-8 (765,971) meets the plain's edge in one point. The dark ground reaches the new lines. F004 and F005 are fixed.

One new finding, medium, for the decorator: in F-8 near (756,1031) the dark ground covers a ledge line, ledge-5, so a step of about 2 yalm looks like an open way. The decorator's handoff says the original hides it as well; the original shows it. A script over all walls and ledges found no other line that the dark ground hides.

Nothing was walked in the game.

## Routes

- West plain, F-8, between the rocks wall-639 and wall-636: looks open, but there is a ledge. Raised.
- West plain at E-8, past the rock wall-682: open on both sides of the rock. Nothing raised.
- West plain to the chasm, F-6 to G-6, and from F-7 by the mended hill to G-7: the tunnels are open at both mouths and lead to the bridges. Nothing raised.
- G-6, the short tunnel east of the chasm: ends closed near (880, 822). Its exit is gone here.
- Chasm bridges to the tunnels at H-8 and H-9, and on to the east plain at I-8 and I-10: open all the way.
- H-7, the north tunnel: closed at its north end. Its south end is ledge-4, with the red arrow down. People get in only by warp, going by the marker Veridical Conflux 8.
- West plain at G-9 to the tunnels at G-10: the south end is closed near (945, 1257). Its exit is gone here.
- Kabhukka's Claws and both mazes: the ways are clearly darker than the hills, and the gas marks lie across their gaps.
- East plain to the Tor: kept from the last run, as the Tor did not change: the two ways up at (1374, 1098) and (1371, 1103) show as openings in the cliff line. The way to the top was not followed ledge by ledge.

## Unsure of

- ledge-5: the step is read from the height map (8.9 to about 11 yalm within 2 px). Whether people can get up it was not tried in the game.
- The Tor was only looked at in the pictures this time. What the last review left open there still stands: skeletons beside some ledges, steps of about 1.7 yalm on the flat top with no line, and the lowest ledge round the bay near (1354, 1131).
- The check for drops lists 81 places beside walked floor with no line close by that the original does not have. I did not look at each one. Apart from the two mended places, the walls are those of the last review.
- F-9, near (788, 1111): the texture shows the ring of a boulder about 9 px wide, and the heights have a few tall remains there. Neither this map nor the original draws a rock. I raised nothing, as the original is approved without it.
- Two markers, verdical_conflux_1 (942, 1262) and maw_abyssea_left (961, 1229), lie a few px outside the drawn floor. They are placed by hand and are not part of the drawing.
""")
