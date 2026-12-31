import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="One clear way leads from the Yuhtunga Jungle exit through the hall to the passage in the south-east, and both ends are open. The west hollow is now a closed pit like the three others, as the editors' feedback asks. The rock shelves in the corners of the east tunnel, up to 3 yalm high, have no ledge."
d['remarks']={"cartographer:west-hollow-pit":"followed: wall-1 is one closed pit on the points of the remark, no floor inside, both old ledges gone, the hall's wall ends on it on both sides",
"reviewer:west-hollow-pit":"kept to: no way in, ledge or arrow asked for at the hollow"}
d['new']=[
{"role":"cartographer","cell":"J-10/b2","box":[1228,1125,1332,1306],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"The wide rock shelves in the corners of the east tunnel have no ledge",
"text":"The height map has rock shelves along the walls here that are wider than 10 px, and the map shows plain floor. W-05 leaves out only a shelf up to about 2 yalm high and no more than 10 px wide; a wider one has its ledge. Two are clear. (1) J-10, inner corner: the floor at (1254,1262) is at -40.8 and the shelf at (1254,1259) at -37.7, a step of 3 yalm; the shelf is about 16 px deep there and reachable.geojson has it out of reach. Its foot runs about (1230,1254), (1240,1257), (1249,1260), (1256,1259), then north along x 1255 to 1258, where the shelf narrows to 10 px. (2) J-9, inner corner: at x 1308 the ground goes from -40.7 to -37.9 between y 1169 and 1172, a step of 2.8 yalm, with 17 px of shelf up to the wall; its foot runs about (1330,1177), (1318,1172), (1308,1170), (1303,1172), then south along x 1304. Two outer corners have the same shelf, lower but 15 to 25 px wide: north-west in J-9, foot about (1260,1165), (1274,1149), (1284,1149), step 1.3 to 1.5 yalm; south-east in J-10, foot about (1299,1260), (1298,1270), (1293,1274), (1285,1281), step 1.3 to 1.7 yalm, where stops.geojson has drops too. Right is a natural ledge line along the foot of each wide part, ending on the wall or tapering out where the shelf gets narrower than 10 px or the step fades. Measure the exact points with measure.py line. The straight strips of 10 px between the corners need none. The middle of the tunnel stays open."},
{"role":"compose","cell":"L-10/b3","box":[1500,1258,1548,1290],"ids":[],"severity":"low","category":"readability",
"title":"Small blotches where the floor changes to the lighter tone",
"text":"The floor climbs here from about -27 to -22 yalm and gets one shade lighter, which is right (H-02). At the change a few spots of the darker and the lighter tone, about 5 to 12 px across, are left over, such as at (1507,1281), (1525,1280) and (1533,1262). They look like marks on the ground. A patch this small has no tone of its own (H-04); the change should be one clean, soft edge from wall to wall."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 205/17 (regeneration ticket)

Two findings: one medium for the cartographer (wide rock shelves without a ledge in J-9 and J-10), one low for compose (blotches in L-10). The change of the ticket, `west-hollow-pit`, is in the map as asked.

## Routes

- Yuhtunga Jungle to the hall, by C-6, C-5, D-5, E-5, E-6, E-7, E-8, F-8: open all the way, nothing across, the exit's arrow and name are clear.
- Through the hall, by F-8, G-8, H-8, H-9, G-10, H-10: the four pits read as pits. The tongue of floor in the middle pit is open to the south-west. The west pit closes the hall's corner with no gap.
- Hall to the passage to 205/16, by H-10, I-10, J-10, J-9, K-9, L-9, L-10, L-11: open all the way. The map does not show the rock shelves in the corners of J-9 and J-10; raised.

The map has no named places.

## What I am unsure of

- **The shelves in J-9 and J-10.** The last review saw the drops there as short steps in uneven rock, and the decorator's handoff `shelf-no-arrow` calls the shelf low. I measured steps of 2.8 to 3 yalm at the two inner corners. The rule on shelves wider than 10 px (W-05) is dated 2026-12-30, after that review. The game map draws plain floor. The two outer corners are lower, 1.3 to 1.7 yalm, and less certain.
- **An arrow at those shelves.** I asked for none. Nobody is known to get onto the inner shelf in J-10. In the south-east corner the data has drops with no way back up nearby; once a ledge is drawn, the decorator should look at it again.
- **The narrow gap beside the middle pit (G-9, about (871,1148)).** The pit's west arm leaves about 5 px of floor to the hall's wall. The data's unseen wall seems to reach the hall's wall there. The game map shows a gap, and both sides are reached by other ways, so I did not raise it.
- **The end at Yuhtunga Jungle (C-6, C-7).** The data's tunnel goes on past the zone line and bends west. The map stops where the game map does (E-02), and I agree.
- **Other drops with no line.** The tool lists 25. Most lie inside the pits or past the zone line. Those at the walls in E-8 and L-10 that I looked at belong to shelves of about 10 px or less, or to rough rock. I did not measure each one.
- **Doors.** `_5p2` and `_5p3` stand across the open tunnel. An earlier session saw no gate there in 3D; I did not look again. `_5p4` is far off the floor.
""")
