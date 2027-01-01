import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map has the game map's shape with true walls, and the ticket's wishes are in it: the mound has its open ledge, and the three dips are ponds with light shores and open ways over them. All eight passages and door _2em are open. One low finding: four boulders that stand free in the halls have no outline."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed: ledge-1 runs along the points given, open to the north, and the three dips, deep water in the brief's table, are cut out of the floor with light shores (wall-3 to wall-8), the ways open.",
"decorator:ticket-2026-12-31":"followed: the three dips are filled with the pond colour from wall to wall, with no barrier and no second edge; the mound rightly has no red arrow."}
d["coverage"].update({
"H-7":"Walls follow the rock and the game map, the crossing is open. The boulder at (1040, 934) has no outline: new finding.",
"I-7":"The pond at (1172, 918) fills the dip from wall to wall, its shores are light and the way to map 10 stays open. The brief's hollow at (1184, 935) is the floor of a small hole in the rock behind an unseen wall, so it is rightly left out (W-07). The boulder at (1136, 922) has no outline: see the finding in H-7.",
"H-8":"ledge-1 stands at the mound's steep side, open to the north, as the ticket asks; its two free ends are meant. Stairs and walls are right. The boulder at (976, 998) has no outline: see the finding in H-7.",
"H-9":"Ways, flight and walls are right. The boulder at (1040, 1190) has no outline: see the finding in H-7."})
d["new"]=[{"role":"cartographer","cell":"H-7/c4","box":[1034,928,1047,940],"ids":["floor-1"],"severity":"low","category":"missing",
"title":"Four free-standing boulders have no outline",
"text":"The same boulder stands in the halls four times, at (1040, 934), (1136, 922), (976, 998) and (1040, 1190). Each is about 12 px across; its top is at about 2.4 yalm, its foot at -1.7 on the open side and at 0.6 to 1.0 on the side of the wall, where a strip of sand runs past behind it (height map and 3D view). The map shows plain floor there. W-08 on the dungeon page asks for a closed outline with bare paper inside for a rock that stands free in a cave, from about 10 px across, also where the game map leaves it out. Right would be one small closed natural outline each, with the floor taken out inside: about (1035, 930), (1041, 928), (1046, 933), (1045, 939), (1038, 939), (1034, 935); the same shape moved by (-64, +64) and by (0, +256); and, turned by half, (1141, 926), (1135, 928), (1130, 923), (1131, 917), (1138, 917), (1142, 921). The smaller rocks beside them, under 10 px, need none. Also in: I-7, H-8, H-9."}]
d["changes"]=[{"id":"F001","status":"fixed","why":"ledge-1 runs along the south and east face of the mound at the points the finding gives, and is open to the north, where the height map shows the slope people walk up."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 86/9

The map is good, and the ticket is followed: the mound in the low hall has its ledge, and the three dips are ponds with the ways over them open. F001 is fixed. One new finding, low: four boulders without an outline.

## Routes

- Map 7 (1056, 832) to map 8 (960, 928), by H-6, H-7, G-7: open and clear.
- Map 7 to map 10 (1184, 896), by H-7, I-7: the way leads over the new pond. Its light shores do not read as walls.
- North hall to the low hall and map 10 (1152, 1056), by I-7, I-8, and by H-7, H-8: both flights read as stairs; people pass the mound on either side.
- Low hall to the pond, by I-8, I-9: it ends at the rock, clear.
- Low hall to map 14 (992, 1216) and map 15 (1120, 1216), by H-9, H-10, I-9, I-10: open and clear.
- South hall to map 11 (1216, 1120), by I-9, J-9: open and clear.
- North hall to map 14 (928, 1152), by H-8, G-8, G-9: through door _2em and over both west ponds, open.

## What I am unsure of

- **The four boulders.** The rule for free-standing rocks is of 2026-12-30, later than the last review. The ground behind each boulder is a narrow strip of sand, and its back is only about 1.5 yalm high, perhaps just climbable. The game map draws none, so I raised it as low.
- **The water hollow at (1184, 935)** is in the brief's table and is not drawn. It is in a small hole in the rock, and an unseen wall runs at its mouth, so I agree with leaving it out. I did not see it in the game.
- **The ponds on the ways.** The data calls them deep water, while the 3D view shows sand. Whether people wade through them I cannot tell; the ticket settles that they are ponds with an open way.
- **The tone of the low hall.** It lies about 10 yalm under the other halls with practically the same tone. That follows from the usual heights, so I raised nothing.
- **Short drops.** The check lists 17, up to 2.3 yalm. I compared them with the height and texture pictures, not each in 3D: scree, banks along the walls and the edges of the stairs.
""")
