import json
d={"format":"remapster-review-delta/1",
"summary":"The four maps fit together: all five passages are open on both maps, at the same place and as wide, and the tunnels run on without a jump. Titles, exit labels, wall lines and floor tone look drawn by one hand. One small difference in detail: map 174/15 has ledges on a slope that 174/2 and 174/16 draw plain.",
"new":[{"map":"174/15","role":"cartographer","cell":"G-9/c4","box":[880,1168,920,1270],"ids":["ledge-tbd88e","ledge-1"],
"severity":"low","category":"design","title":"Two ledges on a slope the other maps draw plain",
"text":"ledge-tbd88e and ledge-1 stand on the east side of the slope down to the south-west chamber. The same slope, with the same banks at its sides, is in the zone several times: on 174/2 at (890, 1050), (780, 1560), (890, 1515) and (1050, 765), on 174/16 at (1195, 875). None of those has a line on its banks, so one thing is drawn in two ways (Z-01). Here too the bank on the west side, at (870, 1195), is at least as steep and has none. The walkable floor runs on over both lines without a break, and the game map draws neither. Right is the slope as on 174/2 and 174/16: take out these two lines and leave the outer wall as it is. Also in: G-10."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, 174 (Kuftal Tunnel)

Seen: 174/1, 174/2, 174/15, 174/16, each whole beside its game map, and the five passages from both sides.

- **Passages**: all five are open on both maps, in the same place and equally wide. The door _4u0 on 174/2, on the way to 174/15, is an opening.
- **Names**: the two exits, Western Altepa Desert (174/1) and Cape Teriggan (174/2), are named as on the game map. No place name is on two maps.
- **Floor**: none is missing from every map. Where maps lie over each other in the zone, the floors are at different heights.

One finding, low: two ledges on 174/15, on a slope that 174/2 and 174/16 draw without lines.

## What I am unsure of

- **The ledges on 174/15**: the banks are steep, 1.6 to 3 yalms over about 1.25. The walkable floor of the data runs on over them, so I take them as floor people can walk. I did not test it in the game. If people cannot walk up there, W-05 asks for the lines, and then 174/2 and 174/16 lack them on the same slopes.
- **Boulders**: 174/1 draws three boulders at (1024, 835). Single rocks on the floor of 174/2, at (824, 825) and (1395, 992), and of 174/16, at (1215, 1010), are not drawn. I raise nothing: the three stand in a row and take most of the way, the others stand alone in wide halls.
- **The pit on 174/16** at (1172, 780): no map of the zone has walked floor below it, so a pit (W-12) seems right. What the game does with somebody who goes in, the data does not say.
- **Floor tone**: the main levels of 174/2 lie about 10 yalms apart, and 174/15 falls by some 40, yet every floor has the plain tone. mapgen's step of tone is 15 yalms each way, and all four maps are alike in this, so it is no finding. Editors may want more contrast in a zone like this.
- **Way past the exits**: on 174/1 it is drawn a little farther than on the game map, to the end of the data; on 174/2 it stops about where the game map stops. Both read well.
""")
