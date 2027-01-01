import json
p='out/review-delta.json'
d=json.load(open(p))
d["coverage"].update({"I-11":"rim joins the south stage at 1152,1434; the 0.9 yalm step at 1126,1392 to 1126,1434 is under about 1 yalm, no line (W-05); the open end of wall-16 is cut square (finding on tapers)","I-12":"south-east corner of the south stage, corners join; clean"})
d["coverage"]["G-7"]+="; the open end of wall-6 is cut square (finding on tapers)"
d["coverage"]["F-8"]+=", its open end cut square (finding on tapers)"
d["coverage"]["H-7"]+="; the side lines end square (finding on tapers)"
d["coverage"]["J-8"]+=", its open end cut square (finding on tapers)"
d["summary"]="A single closed arena: four laid stages with low steps round a natural middle, and a walkway from the north with a flight down. Walls, rim, pillars and steps lie on the data and every way is open. Only the open wall ends are cut square where they should taper."
d["new"]=[{"role":"compose","cell":"G-7/c4","box":[916,934,926,944],
"ids":["wall-6","wall-8","wall-10","wall-12","wall-14","wall-16","wall-20","wall-22","wall-t32f97"],
"severity":"low","category":"design","title":"Open wall ends are cut square, with no taper",
"text":"W-10 lets a wall line that ends in the open taper, a short built wall over a quarter of its length to half its width, and the end of a ledge narrow to a point where a stair only runs beside it. In map.svg the eight slanting walls beside the pillars (wall-6, 8, 10, 12, 14, 16, 20, 22) keep their full 3 px to the open end and stop with a square cut, as at 919,940. The two lower ends of wall-t32f97 at 998,876 and 1050,876, beside the flight, do so too. Right: each slanting wall narrows to about half its width at its open end, and the two side lines of the flight narrow to a point. The gap ends of wall-17 and wall-18 stand at an opening and stay wide. The drawing has plain lines, as the rule asks, so nothing is to change there. Also in: H-7, I-7, F-8, J-8, F-10, J-10, G-11, I-11."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 19/101 (Spire of Dem)

One finding, `low`, for `compose`: open wall ends are cut square instead of tapering (W-10).

## Routes

The map has no exit, passage or named place, so the walk starts at the end of the walkway.

- Walkway end to north stage, H-3, H-4, H-5, H-6, H-7: open all the way, closed at y 384. The flight reads as stairs, its side lines as drops. Raised: the square line ends.
- North stage to the middle, H-7, H-8, H-9: between the pillars and down the low steps. Clear.
- Middle to west stage, G-9, F-9, E-9: up the low steps, between the pillars. Clear.
- Middle to east stage, I-9, J-9, K-9: the same. Clear.
- Middle to south stage, H-10, H-11, H-12: up the steps, through the gap at 1004 to 1026 or round the pillars. Cleared up: the gap is real in the heights, the walkable floor and the 3D view.
- Round the rim by the four corners, G-7 to F-8, I-7 to J-8, F-10 to G-11, J-10 to I-11: closed everywhere, on the edge of the walked floor. Cleared up: the ragged ground outside it is out of reach.

## What the checks print

- lint: the gap and the stub at wall-17 and wall-18 are real; the loose end at 1050,876 is where the flight gets low.
- doors: only the side lines at the ends of the box of _0j1 are meant; nothing crosses the way.
- drops: the steps at the stage corners are 0.8 to 0.9 yalm, two short ones 1.1 yalm over 2 yalms of length. No line is needed (W-05).
- The drops beside the walkway need no red arrow: the flight in the same hall leads back up (E-09).

## Unsure

- Door _0j1 (H-5, y 637): whether it ever opens for players. If not, the map should end there with a wall. The cartographer has asked the editor; the data does not tell.
- The two short steps of 1.1 yalm (1280,1048 and 742,1254) are just over the limit of about 1 yalm. I took them as part of the lower step they belong to.
- There is no game map, so nothing could be compared with it.
""")
