import json,pathlib
p=pathlib.Path('out/review-delta.json'); d=json.loads(p.read_text())
d['coverage']['M-13']="the game map has only its compass there, ours stands in the north-west; nothing is missing"
d['summary']="The map is right and easy to read: every way is open, all four exits can be reached, and the seven new remarks are followed. The six trees are bare, the Crag of Dem stands upright, and the crystal ridges are chains. One blemish is left: the sails of three windmills lie over the edge of the road."
d['remarks']={k:"followed" for k in json.load(open('round.json'))['new_remarks']}
d['new']=[{"role":"decorator","cell":"F-6/c3","box":[789,784,807,807],"ids":["mill-8","mill-8-sails","mill-9","mill-9-sails","mill-11","mill-11-sails"],"severity":"low","category":"design",
"title":"The sails of three windmills lie over the road",
"text":"The upper sail tips of mill-8 (791 to 805, 786) lie on the inner edge of the road's bend, whose southern edge runs from about 791, 792 to 805, 787. The same in F-8: mill-9 (tips at 763 and 777, 1039) and mill-11 (tips at 731 and 745, 1041) reach over the road's southern edge at about y 1039 to 1043. L-07 wants no part of a road covered, and a thing moved to the side no farther than it must. Right would be each mill, body and sails together, a little farther south: about 8 px for mill-8, 6 px for mill-9 and 5 px for mill-11. Also in: F-8."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"rock-7 now stands at 916 to 942, 654 to 673 and the road runs past it unbroken; tree-6 is a bare tree and its branches end short of the road."},
{"id":"F002","status":"fixed","why":"The bend is at 1376, 1064, and the slanted part crosses wall-te91fe at about a right angle near 1355, 1044. That it crosses the road too is fine: the road has no outline, and the game map's leader does the same."}]
p.write_text(json.dumps(d,indent=1))
pathlib.Path('out/report.md').write_text("""# Review r0, Konschtat Highlands (108/0)

All 72 cells looked at. The map is sound. The two open findings, F001 and F002, are fixed. One new finding, low, for the decorator: the sails of mill-8, mill-9 and mill-11 lie over the edge of the road (F-6, F-8).

## The ticket and the remarks

- Trees: all six are tree-bare-3, the variant the ticket names for 108, with their feet where trees-bare puts them. The part of the ticket about burrow hills is for map 105.
- Height tone: the road shows to its end near 782, 1308 (tone-highest-southwest).
- Crystal ridges: both are chains that hide the walls wall-921 and wall-922. The decorator began the eastern chain at 1258, 880 instead of 1280, 882, so that it meets the Crag. The data has the ridge solid there, so I agree.
- The Crag of Dem, its leader and rock-7 are as the remarks ask.

## Routes

Walked on the whole map and on four pictures at zoom 2.

- Valkurm Dunes to the western plain: G-3, G-4, G-5, F-6. Open; the road is easy to follow. Raised: mill-8.
- Western plain to the blind cave in the west: E-7, D-7, D-8. Open; the dashed end is a short tunnel that ends blind (handoff blind-caves).
- Western plain to the south-west and into the gorge: F-8, F-9, G-10, F-10, F-11. Open. Raised: mill-9 and mill-11.
- Western plain to the Crag of Dem: G-7, H-7, H-6, I-6, J-7. Open; the Crag reads as a landmark, and the chain closes the way beside it.
- Crag of Dem to Pashhow Marshlands: J-6, K-5, K-4. Open.
- Crag of Dem to Gusgen Mines: K-7, L-7, M-7. Open; the dashed tunnel has its arrow and name.
- Crag of Dem to the south-east plain: J-8, J-9, K-9, J-10, K-11. Open; the plain has no exit in the data or on the game map.
- South-east plain through the gorges to North Gustaberg: J-11, I-11, H-11, H-12, I-12. Open; the exit fades out and has its arrow.
- South-west gorge to the dead end in the south: F-11, G-11, G-12, G-13. Closed at its end, as on the game map.

## What I am unsure of

- **The tops of the gorge banks** (south and east gorges). The data counts parts of them as reached, and the map leaves them out, as the game map does. The review of 2026-12-27 measured five places, all too steep to climb; I did not measure again. Nobody has tried it in the game. If people can climb there, floor and red arrows are missing.
- **tree-5 and tree-6** (K-7) touch: the top of tree-6 runs into the foot of tree-5. Their feet and height are those the remark trees-bare gives, and the game map has them close together too, so I raised nothing. An editor may want them farther apart.
- **The windmills** are not on the game map. They stand in the data and people walk round them.

## The checks

- Reach, doors, labels and decor-check: OK.
- Lint names four loose ends: both ends of wall-921 and wall-922. They are meant, and the chains hide them.
- Drops lists 32 places with no line: the stair towers of the Crag, the raised parts of the crystal ridge, bank tops in the gorge that are left out, and small rocks or steps. I looked at the list, not at each place close up.
- Leaders flags Crag of Dem for crossing the road and one wall, and for running along the road. It only crosses the road at a slant.
- Stops has three unseen walls, all at the Crag's stair towers, under or beside the landmark.
- M-13: the game map has its compass there. Nothing is missing.
""")
