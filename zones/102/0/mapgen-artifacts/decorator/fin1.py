import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='drops-without-arrows']
h.append({"id":"drop-arrows","for":["reviewer"],"text":"Thirteen one-way arrows on the ledges of stops.geojson (F006). They are smaller where the ground between ledge and gorge is narrow, down to 0.3 at K-11. At D-5 and L-10 the arrow stands farther along the ledge than the finding's spot, where trees or a narrow strip leave no room.","applies_to":{"box":[400,500,1550,1425]}})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
ar=['one-way-'+n for n in 'd5 c6 f6 f7 h8 d8 e8 g10 j6 j7 k7 l10 k11'.split()]
json.dump([
{"id":"F006","reply":"fixed","text":"Thirteen short red arrows, one at each of the twelve places named and a second on the long ledge from J-7 to L-7, at (1515,805). Each has its anchor on the ledge and its head on the low side. Moved along the ledge: D-5 to (548,703), F-6 to (699,742), and L-10 to (1469,1307), where it leads down to the south, as the strip east of (1498,1282) is only about 20 px wide and has a tree. Sizes run from 0.55 down to 0.3. tree-45 moved 12 px west and 4 px up to make room at L-10. None at the gorge rims, D-4, E-10 or G-11.","changed":ar+["tree-45"]},
{"id":"F009","reply":"fixed","text":"tree-31 moved by (4,6) px, tree-46 by (5,1) and tree-51 by (-5,5); all three are clear of the lines. tree-54 moved 5 px west, so that it keeps its distance from tree-51.","changed":["tree-31","tree-46","tree-51","tree-54"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Decorator, map 102/0, r0 of the regeneration\n","""# Decorator, map 102/0, r1 of the regeneration

## Findings of r1

- **F006**: thirteen red one-way arrows on the long ledges, heads on the low side. At D-5, F-6 and L-10 they stand a little along the ledge from the spot named.
- **F009**: tree-31, tree-46 and tree-51 are clear of the lines. tree-45 and tree-54 moved a few px to make room.
""").replace("Water, roads, hills and the other trees are unchanged.","Water, roads and hills are unchanged.")
i=r.index("- The data now lists"); r=r[:i]+"- The arrows at L-10 and K-11 are very small (about 0.3), as the ground there is narrow.\n"
open('out/report.md','w').write(r)
