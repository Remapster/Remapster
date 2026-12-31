import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is sound: the way from the exit through the west tunnel, over the deck and into the east tunnel is open and easy to follow, and walls and floor lie where the data has them. Only one blemish: two small things touch the wall lines."
d['new']=[{"role":"decorator","cell":"J-7/d4","box":[1320,938,1339,956],"ids":["crates-south-east","cart-east-1"],"severity":"low","category":"readability",
"title":"crates-south-east and cart-east-1 touch the wall lines",
"text":"The corner of crates-south-east at (1335, 942) runs into the end of wall-2 at (1337, 941), right at the opening to the east tunnel, so the two lines merge into a blot. It also touches the table beside it. What right looks like: the same crates, 2 to 3 px smaller or farther in, with a little floor visible between them, the wall and the table. Also in: L-7, where the corner of cart-east-1 at (1567, 909) touches the wall wall-t107fe, about 2.5 px from its middle line."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 13/102, Mine Shaft #2716

One finding, low. All 15 cells were looked at. There is no game map to compare with.

## Routes

- Exit to Newton Movalpolos to the deck, by F-9, G-9, G-8, G-7, H-7: open and clear all the way; nothing raised.
- Narrow deck to wide deck, by H-7, I-7, J-7: open. The 3D view shows a palisade with a double gate at x 1166; the gate is as wide as the narrow deck, so the opening is right.
- Wide deck to the end of the north-east tunnel, by J-7, K-7, L-7, M-7, L-6, M-6: open past the two carts. The end is closed by a wall line: the data stops there, with no exit or passage. Raised: crates and a cart that touch the wall lines (low).

## Checks

- lint, reach, doors, labels, leaders and decor-check are clean.
- drops lists two spots of 1.2 yalm beside walked floor, both at (1570, 888): the overturned carts, no ledge.
- stops has no drop. Its unseen walls lie along the edges of the deck, which are drawn.

## Unsure, for an editor

- The north-east tunnel looks open in the 3D view, as its ground simply stops at y 808. The closed line follows E-01; whether the game stops people there is not known.
- The dark pit round the deck is not drawn. W-12 would fill a dark pit brown, but this one has no rim in the data, and T-06 asks for nothing invented round an arena. The cartographer has asked the editor; I raise no finding.
- The line under the title reads "Map #3 - South Entrance". It comes from `zone.json`, and I could not check it here.
""")
