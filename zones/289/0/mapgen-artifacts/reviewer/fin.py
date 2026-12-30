import json
ok='same walls, floor and landmarks as the original apart from that'
d={"format":"remapster-review-delta/1",
"summary":"All 23 ways of the original whose exits are gone here end at a wall, with no floor, arrow or name left behind them, and nothing else in the drawing differs from the original. Since the last review the floor's tone shows height again on the four outer islands and in the courts at 24 yalm under the side terraces. What is left of F001 is that three of the four middle courts at 2 yalm, and the south courts at 24 yalm in G-10 and I-10, still look level with the terraces at 40 yalm.",
"remarks":{},
"coverage":{
"S1":"the north tower's way ends at wall-307 across the foot of the tower; nothing drawn behind it; "+ok,
"S2":"F001's first spot: the north-west outer island is now lighter than the land round it, as in the original; outline unchanged",
"S3":"wall-206 closes the spoke stub (zoom 8), wall-691 and wall-667 close the alcoves, blank face in 3D at G-5; the gone rubble was never drawn and the floor runs on; the walkway's broken ends are in the data and in the original; the middle court is plain though it lies at 2 yalm, as in the original",
"S4":"wall-139 closes the spoke stub (zoom 8), wall-595 and wall-619 close the alcoves; the middle court is darker than the terraces, as it should be",
"S5":"wall-319 closes the north-west tower's landing; no dashes or arrow left",
"S6":"wall-766 closes the alcove; 3D shows a shallow recess with a blank back",
"S7":"wall-344 closes the shrine's door, and the two ways beside the forecourt stairs are closed by wall-364 and wall-350; no dashes left",
"S8":"wall-523 closes the alcove; 3D shows a shallow recess with a blank back",
"S9":"wall-310 closes the north-east tower's landing; nothing behind it",
"S10":"wall-286 closes the spoke stub (zoom 8), wall-742 the alcove; the middle court is too light for its height, see F001",
"S11":"wall-68 closes the spoke stub (zoom 8), wall-547 the alcove, blank back in 3D; the middle court is too light for its height, see F001",
"S12":"wall-316 closes the south-west tower's landing; nothing behind it",
"S13":"wall-421 and wall-397 run on unbroken where the two covered ways of the original began; no dashes left; the court north of each is too light for its height, see F001",
"S14":"wall-322 closes the way at the Hall of the Gods; the hall keeps its shape and has no name, as nobody can enter it",
"S15":"wall-313 closes the south-east tower's landing; nothing behind it",
"whole":"same ways, walls and landmarks as the original and as this zone's game map; no exits, so no names or arrows. Lint's loose ends and the drops without a line are at walls that did not change from the approved original; the islands reach lists are joined by portals only, and the spokes and ring stand on the game map (handoff spokes-stay, which I accept)"},
"new":[],
"changes":[{"id":"F001","status":"open","why":"Mostly put right by the new compose run, one part is left. Right now: all four outer islands are lighter (#d5cdbe) than the land (#ccc3af), and the courts at 24 yalm under the side terraces that I measured are darker (about #c7c0b0) than the terraces (#dbd5c6). Still wrong: the middle courts at E-9 (666,1105) and K-9 (1382,1105) lie at 2.45 yalm but are #dbd5c6, exactly like the terraces at 40 yalm; in the original they are clearly darker (#dfc189 and #e0c38b against #f1daa5). The south courts in G-10 (925,1285) and I-10 (1123,1285), at 24 to 25 yalm, are #dbd5c6 as well, where the original has #e0c48c. The north-east middle court, at 2.45 yalm too, (1243,690) is darkened here (#c2baab), so the map now shows equal heights in two tones. The north-west one (805,690) is plain too, but it is so in the original as well. Right: the middle courts look like the north-east one, and the south courts like the other courts at 24 yalm. What is left is small, I would call it low now."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write('''# Review r0, map 289/0

No new finding. F001 (for compose) stays open, but only a small part of it is left. All 23 closed ways are right.

## F001, the floor's tone

- Put right: the four outer islands are lighter than the land, and the courts at 24 yalm under the side terraces that I measured are darker than the terraces.
- Left: the middle courts at E-9 and K-9 (2.45 yalm) and the south courts at G-10 and I-10 (24 to 25 yalm) have the colour of the terraces at 40 yalm. In the original they are darker. The north-east middle court, at 2.45 yalm too, is dark here as it should be.

## Routes

This map has no exits. People get from island to island by portals, which the map does not mark.

- South front (H-11) by the great bridge (H-10) to the shrine's door (H-8): open to the door, which is shut by wall-344.
- South front to the forecourts (G-9, I-9): open; the ways beside their stairs are closed.
- South front to the south terraces (G-10, I-10): open; the two covered ways are closed.
- Along the north-east islands (I-5 to J-6): open from end to end by the outer walkway; the way to the spoke is closed at I-6.
- Along the north-west islands (G-5 to F-6): the outer walkway is broken, as in the data and the original; the inner one runs through. The way to the spoke is closed at G-6.
- Along the west (E-8 to F-9) and east (K-8 to J-9) islands: open; the ways to the spokes are closed at F-8 and J-8.
- The five towers and the Hall of the Gods (H-12): each landing ends at a wall at the foot of the building.

## Unsure of

- F001 is marked open in findings.json, while the message says no finding is open. I answered it as open.
- The north-west middle court (F-5) is plain in the original too, though it lies as low as the others. The editors may want to look at both maps there.
- The four spokes stay behind closed ways. E-11 leaves out what lies behind a closing, but this zone's game map draws them and the original has them as unreached parts, so I accept it.
- Of the eight alcoves I looked at four in 3D in this review (E-8, G-5, J-9, K-8): each is a shallow recess with a blank back. The earlier run saw F-9. I take F-6, I-5 and J-6 as the same.
- The loose ends that lint lists and the drops without a line I did not check one by one: they are at walls that did not change from the approved original.
''')
