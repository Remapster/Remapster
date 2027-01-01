import json
p='out/drawing.svg';s=open(p).read()
for a,b in [("L441,1543 L470,1576 L511,1542","L438,1545 L453,1567 L476,1573 L511,1542"),("L1583,1545 L1648,1493 L1614,1449","L1583,1545 L1636,1505 L1642,1485 L1614,1449"),("L1226,769 L1211,729 L1157,682","L1226,769 L1206,744 L1184,722 L1157,682")]:
    assert s.count(a)==2; s=s.replace(a,b)
open(p,'w').write(s)
rim=[384,448,1664,1600]
H=[
{"id":"rim-is-visible-edge","for":["decorator","reviewer"],"text":"The rim is one closed natural wall along the edge of the ground in the texture map, with the grass tufts smoothed off. An unseen wall of the game (stops.geojson) runs inside it, up to about 37 px in, along much of the rim. It has no line of its own, as two lines side by side would look like a ledge. Both barriers in the brief (H-4, E-9) lie at or just inside the rim and are covered by it.","applies_to":{"box":rim}},
{"id":"closed-arena","for":["decorator","reviewer"],"meant":True,"text":"The data has no exit here, so the rim has no opening (T-06). svgq reach reports the whole arena as an island for that reason.","applies_to":{"box":rim}},
{"id":"stains-left-out","for":["reviewer"],"text":"All 26 traced wall lines are left out on purpose: they are edges of flat dark stains at the feet of the posts, 0.1 to 0.2 yalm high.","applies_to":{"box":[640,544,1408,1312]}},
{"id":"posts","for":["decorator","reviewer"],"text":"25 square stone posts, about 12 px wide, stand on the plain floor and have no wall lines (W-05). They are what people find their way by here. Whether to draw them as landmarks is the decorator's choice. The surveyor's centres in brief.md are map units: times 4 gives px, so 242,144 is 968,576. The broken beams that join them at 7 and 12 yalms are no floor and no bridges.","applies_to":{"box":[640,544,1408,1312]}},
{"id":"other-islands-left-out","for":["decorator","reviewer"],"text":"The other pieces of land in the pictures are not drawn: they are not floor of this map, and nothing is drawn round a single arena (T-06). In the north-west the rim runs across what looks like one piece of ground in the texture map, but the dark land there lies about 40 yalms lower.","applies_to":{"box":[640,540,890,810]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: Apollyon 38/107, r0

No remarks and no findings were open.

## Drawn
- One floor piece, natural ground, level 0.
- One closed natural wall round it, the rim. It follows the edge of the ground in the texture map, without the grass tufts.

## Left out on purpose
- The 26 traced wall lines: flat stains round the feet of the posts.
- The posts (for the decorator) and the broken beams above them, which are not floor.
- The other islands, which belong to no floor of this map.
- A line of its own for the unseen wall just inside the rim.

## Unsure
- The unseen wall stops people up to about 37 px (4.6 yalms) before the drawn rim. The map shows the ground people see, which is slightly more than they can walk on.
- There is no game map to compare with, so shape and ground colour rest on the texture and height maps alone.
''')
