import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ticket's change is on the map: the east side of the fallen log moved about 4 px west, and its outer line and fill moved with it. All five ways to the other maps are open, every part can be reached, and nothing else needs a change."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"wall-3 now runs at x 962, 964, 966.4 and 968.8 on y 1036, 1040, 1044 and 1048, along the inner foot of the wood in the texture map, and still joins the bank at its north end. In the height map the high part of the wood begins at x 963.5 on y 1036. The 4 px are the small end of what was asked, and the texture map bears them out. log-east and log-east-fill moved with it, and the way between the two sides reads as open."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 264/6, Yorcia Weald [U] (regeneration ticket of 2026-12-31)

All 16 cells were looked at. The ticket's change is on the map, F001 is fixed, and there is no new finding.

## The fallen log (F001)

wall-3 moved about 4 px west, and log-east and log-east-fill moved with it. The line now follows the inner foot of the wood in the texture map and still joins the bank at its north end. The way between the two sides is open.

## Routes

- West way to 264/4 to the north way to 264/4: G-7, H-7, H-6. Clear.
- North way to the hollow tree: H-6, H-7, I-7. Clear; the bay reads as the inside of the tree and ends at its back.
- North clearing to the dead-end bay in the west: H-7, H-8, G-8. Clear; the bay is closed all round, as in the floor data.
- North clearing through the fallen log to the large clearing: H-8, G-8. The log's sides leave the way open.
- Large clearing to the west way to 264/0: H-9, G-9. Clear.
- Large clearing to the lower clearing: H-9, H-10. Clear.
- Lower clearing to the west and south ways to 264/9, straight and by the loop round the island: H-10, H-11, I-10, I-11. Clear both ways.

## Checked and left as it is

- Doors: _pe2 and _pe4 are flagged because their boxes reach into the banks. The ways there are open. _7b5 stands free in the large clearing.
- Drops: the tool lists 8 with no line, at most 2.4 yalms high. By their places I take them for lower steps of the banks and for wood, roots or plants. I did not look at each one in 3D.
- Unseen walls: one lies round the south end of the log's east side and fits its new place. The other is 0.3 long, in the large clearing, and closes nothing.

## Unsure

- The tops of the rock banks are left out as ground nobody reaches. The walkable data counts some of them as floor, and some banks rise at only about 36 degrees. The surveyor judged this from the pictures; neither of us measured it. If people can get up there, parts of the map are missing.
- The height map shows the foot of the log's east side clearly only on y 1036. Farther south its place rests on the texture map.
- The game map shows only faint treetops and does not line up with the data, so the outline of the wood could only be compared roughly.
""")
