import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["G-11"]="way south to 275/7 open, solid sides that fade out"
d["summary"]="The root in H-9 is drawn as the remarks ask, and the older shape is gone. Every way is open and every wall joins. Two marks of the decorator go against rules of 2026-12-30: the red arrows in the great hall, which has a ramp back up, and the outline of the low platform in the west hall."
d["remarks"]={
"cartographer:root-outline":"followed: wall-13 has the eight points of the remark, is closed, natural, about 12 px across, has bare paper inside and no hole or pit mark; the floor is whole all round it",
"decorator:old-root-shape-out":"followed: the shape roots is gone from decor.svg, and no stencil or other shape stands in its place",
"reviewer:root-outline":"followed: the outline is as described and is not raised; the other five roots of the zone cannot be seen from this sandbox"}
d["new"]=[
{"role":"decorator","cell":"G-7/d4","box":[930,924,970,1052],"ids":["drop-north","drop-south"],"severity":"medium","category":"design",
"title":"Red arrows in the great hall, though a ramp leads back up",
"text":"drop-north and drop-south mark the two terrace edges as one-way drops. In a hall, a ledge people can drop down has no arrow where stairs or a ramp in the same hall lead back up (E-09, decided 2026-12-30, with this zone's 275/5, H-7 as its example). Here the floor between the two pillars is such a ramp: along v 988 the height map falls evenly from 178.1 yalms at u 914 to 170.4 at u 962, about 8 yalms over 30, with no edge. So the arrows tell a player that there is no way back when there is one a few steps away. Right: take out drop-north and drop-south and put nothing in their place. The ledge lines ledge-t4ea1c and ledge-t301e3 and the walls beside them stay as they are. Also in: G-8/d3, H-7/a4, H-8/a2."},
{"role":"decorator","cell":"F-8/b1","box":[726,978,746,998],"ids":["platform-top"],"severity":"low","category":"design",
"title":"The low platform in the west hall has an outline",
"text":"platform-top outlines the raised middle of the stepped platform. A platform up to about 1.5 yalms high has a line only where the game map draws one, alike on all maps of the zone (W-05, decided 2026-12-30). The height map has the hall's floor at 190.1 yalms and the platform's top at 191.5, and the game map draws nothing in this hall. F001 left this thin line as a choice before that rule was there; the rule goes before it. Right: take out platform-top, so that the hall is plain floor."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 275/4, regeneration ticket

The three changed remarks are followed: the root in H-9 is the closed outline wall-13 with bare paper inside, and the older shape is gone. Two new findings, both for the decorator:

- **Red arrows in the great hall** (medium): drop-north and drop-south go, as the ramp between the pillars leads back up (E-09).
- **Outline of the low platform in the west hall** (low): platform-top goes, as the platform is about 1.5 yalms high and the game map does not draw it (W-05).

Earlier reviews accepted both marks. The rules they go against are dated 2026-12-30, after those reviews.

## Routes

- 275/1 to the great hall, by G-5, H-5, H-6, G-6, G-7: open all the way.
- 275/5 (door _7mm) to the great hall, by I-7, I-6, H-6, G-6, G-7: open; the darker floor in I-5 and I-6 is the low part at 150 yalms.
- Round the north ring, by H-5, I-5, I-6, H-6: open.
- 275/5 (door _7ml) to the great hall, by I-7, H-7: open.
- 275/8 (door _pm5) to the great hall, by I-8, H-8: open.
- Great hall, west to east, by G-8, H-8: the ramp between the pillars is plain floor. The arrows beside it suggest that there is no way back up; raised.
- Great hall to the west hall, by G-8, F-8: open; the diamond in the west hall explains nothing to a player; raised.
- Great hall to 275/7, by G-8, G-9, G-10, G-11: open.
- Great hall to 275/8 (door _pm6), by G-9, H-9, I-9: open; the root reads as a thing to walk round, with floor on all sides.
- Round the south ring, by G-9, H-9, H-10, G-10: open.

The map has no named places and no exits to other zones. The game map shows no landmark that is missing here.

## Unsure of

- **The platform's height.** It is 1.4 to 1.5 yalms over the hall's floor, right at the limit of the rule ("up to about 1.5 yalms").
- **The other maps of the zone.** The roots, and any platform like this one, on the other maps are not in this sandbox. The zone reviewer should see that they are drawn alike (Z-01).

## What the checks still list, and why it is fine

- lint: 14 stubs. All are door jambs, 3 px each, that narrow an 18 px corridor to a 12 px doorway.
- reach: two islands, the narrow ledges at 176 yalms beside the pillars. They are about 11 px wide, so both of their lines stay (W-05).
- drops without a line: the tallest are lintel tops over the corridor mouths, not floor. The low ones by the hall's east wall are a narrow shelf at the foot of the wall, which has no line (W-05).
""")
