import json
json.dump([{"id":"F004","reply":"fixed","text":"Added one stencil rm-one-way on decorations at the mouth, pointing east, with its anchor at (640, 1248) and K 0.3, the smallest L-06 allows. In the preview the red runs from x 635 to 650, before the way fades out, with about 1.6 px free above and 1.1 px below to the wall lines: at K 0.3 the 2 px of E-09 do not fit in this way. The brown arrow and the name are unchanged.","changed":["one-way.west-ronfaure"]}],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
h.append({"id":"one-way-arrow-small","for":["reviewer"],"applies_to":{"box":[624,1240,662,1256]},"text":"The red arrow at the mouth to West Ronfaure (F004) has K 0.3, the smallest L-06 allows. The way is 9 px wide between its wall lines, so 1 to 2 px stay free beside the head, a little less than the 2 px of E-09."})
h.append({"id":"no-other-one-way","for":["reviewer"],"applies_to":{"box":[856,780,1256,1256]},"text":"No other red arrow is drawn. The drops in stops.geojson lie at the trap lids in the floor, which are plain floor (dungeon page) and holes, not ledges. The place at (1120, 801), where people only arrive from 167/15, is the foot of a drop from the map above, inside the north square room: it has no mouth and no edge on this map for an arrow to cross."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','a').write("""
## Run of 2026-12-30, round r0
- F004, the ticket's point (E-09): the exit to West Ronfaure now has the red one-way arrow at its mouth, pointing east, the way people can go. The brown arrow, the name and all stairs are unchanged. Looked at in the preview beside the game map; the checks are clean.
- Unsure: the way is so narrow that the arrow has the smallest size allowed (K 0.3). It is easy to miss when the whole map is in view, and has 1 to 2 px free on each side, not quite the 2 px of the rule.
- No other place got a red arrow: the drops in the data are the trap lids in the floor, and the spot at I-6 where people arrive from 167/15 is the foot of a drop from above, with no edge on this map.
""")
