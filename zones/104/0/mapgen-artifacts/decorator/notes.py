import json
f='out/handoff.json'; h=json.load(open(f))
h=[e for e in h if e['id']!='ledge-6-beside-chain']
for e in h:
    if e['id']=='tree-count':
        e['text']="The game map has about 120 small trees. 56 are drawn, the number the remark pine-stencil gives, in the same groups, with the stencils pine-1 and pine-2 at 22 to 26 px width. None stands on the trail or in the water."
    if e['id']=='trees-left-out-r1':
        e['text']="Three trees of the game map are left out, at F-7 (773,865), G-9 (896,1190) and K-10 (1401,1315). They had no room beside the ledges as conifers. The remark pine-stencil counts 56 trees and says that these three do not exist, so they stay out."
    if e['id']=='no-arrow-new-ledges':
        e['text']="ledge-1, ledge-2, ledge-3, ledge-300 and ledge-301 have no red arrow. Nobody gets onto the raised grounds behind ledge-1, ledge-2, ledge-3 and ledge-301, which are closed all round (raised-grounds-bare), nor, in the data, onto the high side of ledge-300."
h.append({"id":"island-pine","for":["reviewer"],"text":"The tip of the pine on the lake's island (tree-island) reaches the islet's north shore line. The remark pine-stencil fixes its foot at 1055,681 and its width at 22 px, and allows the crown over the lake.","applies_to":{"box":[1038,650,1073,690]}})
h.append({"id":"water-names-kept","for":["reviewer"],"text":"Three of the four water names stay off the middles that water-names.json suggests, by 50 to 95 px. They are smaller than on the game map, so the side that faces the water, or the leader, stays where the game map prints it (N-08). Vadout Brook is on its suggested place.","applies_to":{"box":[340,465,1430,1650]}})
json.dump(h,open(f,'w'),indent=2,ensure_ascii=False)
open('out/report.md','a').write('''
# Run of 2026-12-31, round r0

**Remark pine-stencil: done.** All 56 trees are pines now, 28 pine-1 and 28 pine-2, with their ids and `data-tree="pine"`. They are 22 to 26 px wide, 24 on average, and 28 are mirrored. Every foot is on its old px, but for the four with a new one: tree-11 (1214,819), tree-40 (903,1424), tree-41 (989,1460) and tree-island (1055,681), which is 22 px wide. No two neighbours have the same stencil facing the same way.

The outlines of all pines were measured against walls, ledges, trail, water, names, hills and each other: each keeps at least 2.5 px. I looked at every tree in the finished picture too. The one exception is tree-island, whose tip reaches the islet's shore line.

**Remark crystal-ridges-as-chains: done in the last run, unchanged.** The cartographer has since put ledge-6 under the middle of the chain at L-7.

Water, trail, landmarks and labels are unchanged. The label and decor checks are clear.

## Unsure

- tree-island: its tip lies on the north shore line of the islet. The foot and the width are the remark's.
- Lake Mechieume, Maiden's Spring and Tisaret River stay where they were, not on the middles that water-names.json suggests. There the smaller names would come away from the place where the game map starts them (N-08).
- Of the older points above, these are settled: the piece of ledge-6 beside the chain, and the ramps, which are closed now.
''')
