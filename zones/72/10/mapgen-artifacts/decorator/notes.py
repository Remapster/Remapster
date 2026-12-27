import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='small-one-way-arrow']
h.insert(0,{"id":"one-way-arrow-place","for":["reviewer"],"text":"The red one-way arrow has the stencil's own size (F001). The ledge crosses it 20 px further along its shaft than the stencil's anchor, on purpose: with the anchor on the ledge no direction leaves the arrow clear in this hall. Its ink clears the platforms, the column and the walls by about 1.5 px; its light border pales the column and the wall beside the head a little.","applies_to":{"box":[1014,1040,1080,1122]}})
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The arrow now has the stencil's own size, 112 by 40 px, and crosses the ledge at (1055, 1084) on the east side, turned 54 degrees. Its ink is clear of the platforms, the column and the walls, by about 1.5 px at the tightest. For that the ledge crosses the shaft 20 px past the stencil's anchor. The light border still pales the column and the wall beside the head a little. I could not compare it with 72/9, which is not in my sandbox.","changed":["one-way-hall"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("# Decorator, map 72/10, round r0\n\nThere were no remarks and no findings.\n","# Decorator, map 72/10, round r1\n\nThere are no remarks.\n\n## Findings\n\n- F001, fixed: the one-way arrow has the stencil's own size. In r0 I halved it after one try at the west side; a search over places and directions shows that the full size does fit on the east side.\n")
a=s.index("- The one-way arrow is half"); b=s.index("- The teleporters are not")
s=s[:a]+"- The one-way arrow fits tightly, about 1.5 px clear of the nearest lines, and the ledge crosses it 20 px past the stencil's anchor. Its light border pales the column and the wall beside the head a little.\n"+s[b:]
open(p,'w').write(s)
