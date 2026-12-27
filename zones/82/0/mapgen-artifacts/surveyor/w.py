import json
def b(*a): return {"box":[v/4 for v in a]}
C=["cartographer","decorator","reviewer"]
h=[
{"id":"closed-land-stays-in-pictures","for":C,"text":"The trim is unchanged. The texture and height pictures and the wall preview still show the ground behind the palisades at K-7, J-9 and D-11, because it is real ground of the game's data. That is no reason to draw it: walkable.geojson has no walkable floor there, and E-11 leaves it out. The preview has no line, or only pieces, along the palisades."},
{"id":"closing-k7","for":C,"text":"Palisade right across the valley, seen in 3D without a gap: from the rock at about px (1342, 885) by (1346, 916) and (1348, 950) to the rock at about (1350, 972). All ground east of it, px (1341, 782) to (1554, 974), is out of reach and has no other way in: leave out its floor and lines (E-11). The two watch platforms at px (1362, 897) and (1366, 958) stand behind it.","applies_to":b(1334,782,1554,974)},
{"id":"closing-j9","for":C,"text":"Palisade in two runs with a bend, from the north rock at about px (1233, 1102) by (1223, 1113) and (1216, 1120) to the south rock at about (1216, 1132). All ground east of it, with the pond at about px (1296, 1170), is out of reach: leave out its floor, lines and pond (E-11).","applies_to":b(1213,1100,1360,1232)},
{"id":"closing-d11","for":C,"text":"Palisade straight across the way at x 577 px, from about y 1364 to 1388, seen in 3D without a gap. The exit behind it is gone. All ground west of it is out of reach: leave out its floor and sides (E-11), so the map ends at the palisade.","applies_to":b(434,1326,578,1394)},
{"id":"still-reached","for":C,"text":"These are not closings of E-11 and stay as drawn: the caves at E-6 and J-8 (exit gone, but people still walk in to their ends), the ways behind the seven gates _2a0 to _2a6 (walkable floor on both sides), and the free palisades people walk round (G-6, I-6, I-7, J-8, I-9)."},
{"id":"lake-north-shore","for":C,"text":"The north shore of Lake Mechieume is out of reach too, but rocks close it, no gate, wall or palisade, and the brief lists no change of the game there. So E-11 does not apply and it stays as it is.","applies_to":b(911,580,1145,646)},
{"id":"spore-hollow-name","for":["decorator","reviewer"],"text":"The game map prints the name Spore Hollow at about px (1336, 803) to (1620, 803), between the open valley of L-6 and the closed land of closing-k7. The data does not say which of the two it names. If it is the closed land, the name goes with it (E-11); please check against the original.","applies_to":b(1336,780,1624,830)},
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 82/0 Jugner Forest [S], round r0

## Trims

One trim, `forest`: the whole forest floor with the tree canopy cut away 4 yalms over it. It is unchanged. The cover passes with 99.2 % of the floor people reach.

## The ticket (#350)

The ticket needs no change of the trim. The ground behind the closings is real ground, so the pictures keep showing it; the walkable floor already stops at each closing. Leaving that land out of the drawing is for the cartographer and the decorator. I looked at each closing from above and in 3D, and `handoff.json` gives its line and the land behind it:

- K-7: palisade across the valley, land to the east.
- J-9: palisade with a bend, land to the east with its pond.
- D-11: palisade at the old west exit, land to the west.

The caves at E-6 and J-8, the ways behind the seven gates and the palisades people can walk round are still reached, so they stay.

## Floor no picture shows

17 patches, all floor nobody reaches. By their heights and places 16 are hilltops and high ground outside the map; one is the lake (px 1008, 567). None was given a trim.

## Remarks and findings

None for the surveyor.

## Unsure

- Spore Hollow: its name on the game map lies between the open valley at L-6 and the closed land at K-7. I cannot tell from the data which it names.
- The north shore of the lake is out of reach behind rocks. I take it to be the same in the original, since the brief lists no change there; I have not seen the original's data.
- The ends of the palisade lines are read from the pictures, good to about 4 px.
""")
