import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('stairs-landings','north-ledge-no-arrow')]
for e in h:
    if e['id']=='ring-holes': e['text']="The two openings inside the ring are holes. They carry no one-way arrow and no decor of mine, by W-11, W-12 and E-09; compose fills them. The four rock pillars (ring-pillars) are the cartographer's; no decor of mine touches them."
    if e['id']=='stairs-whole-climbs': e['text']=e['text'].replace('New by F-08: twelve','By F-08: twelve')
h.append({"id":"north-ledge-arrow","for":["reviewer"],"applies_to":{"box":[984,764,1000,798]},
"text":"New: a small one-way arrow (E-09) at (992, 782), pointing north, into this map. The brief marks the way from 151/4 there as 'people only arrive here', and in 3D the corridor of 151/4 lies open on top of the stone face, about 6 yalm up. The wall line under it stays. The arrow has the smallest size allowed, 0.3 (L-06); its head is about 6 px wide in a corridor with about 9 px between the ink, so slightly under 2 px stay free on each side. The mark in the brief's exit table is set by hand; I know of no trial in the game."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# 151/2, round r0 (regeneration ticket: the ring's rock pillars)

No remarks and no open findings for the decorator, so there are no replies.

Changed:
- One-way arrow (E-09) at the closed end of the north corridor, (992, 782), pointing north. The brief marks the way from 151/4 there as arrival only, and in 3D that corridor is open on top of the stone face. Size 0.3, the smallest allowed (L-06).
- handoff.json: two entries that no longer hold are out: no arrow at the north ledge, and extra stair lines of compose on the landings (today's preview has none).

Checked and kept:
- The four new rock pillars (ring-pillars): no decor lies on or near them, so nothing had to move. The floorplan is untouched.
- Twelve flights of stairs, the idol, the two braziers.
- Labels: none. The game map prints only the title, and the map has no zone lines. Passages get no name (E-04).
- Water: none, as on the game map.
- The ring's two holes: no arrow and no decor (W-11, W-12, E-09).

Unsure:
- The arrow rests on a mark set by hand in the brief, not on a trial in the game that I know of. In the narrow corridor slightly under 2 px stay free beside its head.
- 151/4 should have the same arrow at its end of the way (E-09). I cannot see that map's drawing.
- Whether the braziers help: the game map does not draw them, nor the idol.
""")
