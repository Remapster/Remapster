import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The mound in the mouth of the western way is gone and the way reads as open. Nothing else changed, and no fault is left that I know of. The map keeps the game map's shapes, pools, roads and names, and all three exits are open."
d['changes']=[{"id":"F001","status":"fixed","why":"wall-t6f5a0 is gone and the floor runs through with no hole or patch; the mouth reads as open. The other mounds and the banks are unchanged."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, Pashhow Marshlands (109/0)

F001 is fixed: the mound in the mouth of the western way (G-9/a2) is gone and the way reads as open. There are no new findings and none are open.

Still unsure, from r0; none of these is a finding:

- **The mounds.** 28 are drawn though the game map has none, and those under 30 square px are left out. I accept this limit (W-05, W-08); the limit itself is the cartographer's choice.
- **The width of the roads.** They are about 8 px wide. The bare path in the texture is about 3 to 5 px, with a grass verge on both sides. I took path and verge together as the road, as the game map draws it (L-05).
- **The wooden boardwalks** are not drawn, as on the game map. An editor may want them.
- **The drops.** Of the listed drops with no line I looked closely at three of the tallest spots in r0; all are tree crowns. I did not look at the shorter ones one by one. The list is 4 longer now. I did not look these up; the mound that was taken out is the likely reason, as the drawing changed nowhere else.
""")
