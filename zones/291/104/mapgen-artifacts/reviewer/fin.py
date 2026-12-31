import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map shows a pond and the stream that leaves it to the south, with a closed shore and bamboo all round. Shore, rocks and water agree with the texture and height maps, and nothing misleads. Three blemishes are left: the shore line gives way to the rock on the east bank, the stream's water runs out under the ruler, and there is no title or compass."
d["remarks"]={"decorator:wood-round-the-arena":"followed: the 3D pictures show bamboo on the slope on all sides, and wood.bamboo stands all round the rim with the bamboo stencil, open only where the stream leaves"}
d["new"]=[
{"role":"decorator","cell":"K-12/d4","box":[1408,1550,1450,1616],"ids":["rock-east"],"severity":"low","category":"design",
 "title":"rock-east covers the shore line",
 "text":"The fill and the straight east side of rock-east (x 1443, y 1555 to 1611) lie over wall-1. For these 56 px the dark 3 px shore turns into a thin light brown line, so the shore seems to break off at the rock. The wall lies on top where a lighter line meets it (W-04). Right: the rock's outline is open on its east side and its two ends stop on wall-1, and its fill ends at the inner edge of the wall, about x 1441, so that the shore runs past it at full strength. Shape and place of the rock are right. Also in: K-13."},
{"role":"compose","cell":"J-15/b4","box":[885,1984,1345,2048],"ids":["water.pond"],"severity":"low","category":"design",
 "title":"the stream's water runs on under the ruler",
 "text":"wall-1 and wall-3 stop at the frame (y 1984), but the fill of water.pond goes on to y 2048. Below the frame it shows as a green patch without banks under the ruler and the letters I and J, and spreads west to about x 885. Inside the frame all is right. Expected: the water of a stream ends at the frame with its banks. If S-05 means the ruler's strip too when it says the edge of the map, this can be closed."},
{"role":"compose","cell":"O-1","box":[64,64,1984,1984],"ids":["ornaments.gen"],"severity":"low","category":"missing",
 "title":"no title and no compass on the map",
 "text":"The layer ornaments.gen is empty: the finished map has ruler and grid letters, but neither title nor compass (N-12). wood.bamboo fills the land out to the frame, so no empty corner is left for them; the decorator's handoff title-and-compass-room says that its preview had neither without the wood as well, so the wood may not be the reason. To check: whether they are left out for want of room or for another reason. If it is room, the handoff offers to cut the wood back in the north-east or south-west corner."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 291/104, Reisenjima

The map is one pond, the stream that leaves it to the south, three rocks and the bamboo round them. There is no game map, exit, passage, door, label or drop with a way down. All 39 cells were looked at; three findings, all low.

## Routes

- eschan_portal_9 (H-8) to the three geas_fete_pop markers (H-7): open water all the way, no line across. Clear.
- The portal round the shore, by E-4, D-7, F-10, I-11, K-9 and J-4: one line without a gap. A player would think they cannot leave the pond, and the data agrees: the shore rises about 0.9 yalm and the bank behind is about as steep as people can walk or steeper.
- The pond to the stream, by J-11, K-12, K-13, K-14 and J-15: the narrows show the large rock and the gap east of it, about 1.4 yalms wide in the data. The stream runs open to the south edge. The data has no exit there, so no arrow is missing. Raised: the shore line behind rock-east.

## Checks

- lint: the two loose ends, wall-1 and wall-3 at y 2048, are the open banks at the map's edge. Right.
- decor-check: rock-east on wall-1. The decorator means it, but it hides the shore line; raised.
- reach, doors, drops, labels, leaders: nothing to look at. With no exit on the map, reach proves little here.
- Traced walls lie up to 14 px inside the drawn shore. The texture and height maps put the edge on the drawn line.
- The large ground nobody reaches (7520 square yalms of bank and slope) is paper with no floor. Right.

## Unsure

- Whether people wade in the pond. The portal and markers stand on its bed, but the data calls it deep water, so by W-12 it is water. The cartographer asks the editor; the shore would be the same either way.
- Whether people can pass the large rock into the stream.
- Whether water under the ruler is meant (S-05), and why title and compass are missing.
- How wide the open bank is: the decorator read about 120 px by eye. In the 3D pictures it looks right, but it was not measured.
""")
