import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('shared-exit-arrows',)]
new=[
{"id":"signs-second-arrow","for":["reviewer"],"applies_to":{"box":[536,900,650,950]},
 "text":"The hand-drawn arrow of second-yuhtunga-arrow at (540 to 600, 914) is taken out on purpose. Four ways lead to Yuhtunga Jungle, so each ends at a sign and has no arrow (E-12, Akaden and Spalose, 2026-12-30, later than the remark). The sign does what the remark wanted: the road no longer reads as a dead end. My preview shows no signs yet, only the old names and arrows, so please check that the lower road, which ends at about (612, 912), gets its sign. If it gets none, the arrow has to come back: the remark has its two paths."},
{"id":"signs-expected","for":["reviewer"],
 "text":"By the brief's exits, signs are due at nine ways: Yuhtunga Jungle at z3g0, z3g2, z3g4, z3g6; Temple of Uggalepih at z3gc, z3ge, z3gg, z3gi, z3gk. Ifrit's Cauldron (two ways) and Den of Rancor (one) keep name and arrow. I left all exit labels as they were."},
{"id":"signs-tree-9","for":["reviewer"],"applies_to":{"box":[1308,1160,1352,1200]},
 "text":"The way at (1334, 1172) ends about 6 px above the crown of the single tree tree-9. I could not see how large the sign is there. If they touch, the tree makes way (E-12): some px down is enough. I left it, as jungle-trees keeps the places."}]
for e in h:
    if e['id']=='exit-names-moved':
        e['text']+=" With signs (E-12) the three names of the Temple of Uggalepih no longer show; the two of Ifrit's Cauldron still do."
json.dump(new+h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Yhoator Jungle, 124/0, decorator, r0

A run for a regeneration ticket: this map gets entrance signs (E-12). No findings were open.

## Changed

- The hand-drawn exit arrow on the lower road to Yuhtunga Jungle (E-7) is taken out. Four ways lead to that zone, so each gets a sign in place of name and arrow, and the arrow would stand beside the sign.
- Nothing else is changed. The exit labels stay as they were, as E-12 asks.

## Remarks

- second-yuhtunga-arrow: no longer carried out as written. The editors' rule on signs (Akaden and Spalose, 2026-12-30) is later than this remark by Bev and says no arrow. The remark's aim, that the road does not read as a dead end, is now up to the sign.
- jungle-trees: done in the last run, unchanged.
- temple-one-way: done in the last run, unchanged. The two red arrows mark drops, not exits, so they stay.

## Looked at

- The clearing at H-8 has new west and east walls: no tree or other shape of mine touches them or the dashed ways.
- The checks of labels and decor report nothing.

## Unsure

- My preview draws no signs, only the old names and arrows. I have not seen a sign on this map, so its size and place are unchecked.
- The single tree at (1330, 1205) stands close under the end of the way at (1334, 1172). It may have to move some px down for the sign.
- The wood at (900, 1310) still shows a single tree, and one tree stands behind the palm at (815, 1064). jungle-trees keeps the areas.
""")
