import json
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('L1484,712 L1483,703"/>','L1484,712"/>')
sub('d="M1483,703 L1472,703','d="M1484,712 L1483,703 L1472,703')
sub('L1629,1303 L1638,1302"/>','L1629,1303 L1638,1302 L1639,1293"/>')
sub('d="M1638,1302 L1639,1293','d="M1639,1293')
open(p,'w').write(s)
b=["decorator","reviewer"]
H=[
{"id":"g9-palisade","for":b,"applies_to":{"box":[880,1080,942,1182]},"text":"G-9: a palisade with a shut gate stands across the way to the gone exit (wall-133, a built wall on purpose). The gate is at about (916, 1088). The brief's table does not list it. The map ends at the palisade and nothing is drawn behind it (E-11): no floor, lines, name or arrow belongs there."},
{"id":"l6-closed","for":b,"applies_to":{"box":[1450,632,1556,718]},"text":"L-6, by the remark l6-boats-shut: the way north ends at a natural wall from (1461, 704) by (1472, 703) to (1483, 703), just behind the two wrecked boats that lie side by side at about (1468, 709) and (1477, 708). Everything north of it is left out, though the data has floor there. The two boats are in front of the wall and have no line of their own; as a landmark they would show why the way ends. A third boat at about (1475, 701) lies behind the wall: leave it out."},
{"id":"m10-closed","for":b,"applies_to":{"box":[1580,1280,1652,1426]},"text":"M-10, by the remark m10-boats-shut: the way southeast ends at a natural wall from (1619, 1302) by (1629, 1303) to (1638, 1302), just behind the two southern wrecked boats at about (1625, 1295) and (1634, 1296). Everything south of it is left out, though the data has floor there. All three boats, the third at about (1630, 1287), are in front of the wall and have no line of their own; as a landmark they would show why the way ends."},
{"id":"b8-closed","for":b,"applies_to":{"box":[205,942,342,1040]},"text":"B-8, by the remark b8-tunnel-shut: the beach ends at a natural wall along the mangroves, from the shore at (230, 949) by (235, 956) and (245, 957) to the cliff at (249, 966). The tunnel, its group tunnel-gustav and the corner of the beach before it are left out: no name or arrow for the tunnel. The edge of the sea west of the wall (wall-112) stays on purpose, so between it and the new wall lies land without floor, where the mangroves stand. The cliff has a gap there from (217, 970) to (249, 966), also on purpose."},
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Dynamis - Valkurm, 39/0, round r0

This run had three new remarks and no findings. I did all three and left the rest of the drawing as it was on master.

## The remarks

| remark | what I did |
|---|---|
| l6-boats-shut (L-6) | The way north ends at a natural wall from (1461,704) by (1472,703) to (1483,703), behind the two boats that lie side by side. All floor and walls north of it are gone. |
| m10-boats-shut (M-10) | The way southeast ends at a natural wall from (1619,1302) by (1629,1303) to (1638,1302), behind the two southern boats. All floor and walls south of it are gone. |
| b8-tunnel-shut (B-8) | The tunnel is gone, with its floor, both dashed sides and its group. So are the corner of the beach and the two short ends of the cliff. A natural wall along the mangroves closes the beach, from (230,949) by (235,956) and (245,957) to (249,966). The edge of the sea keeps its course; it only has one more point, where the new wall meets it. |

## The handoff

- New entries for the three places replace k5-way, boats-l6, l11-way, boats-m10 and b8-tunnel.
- g9-palisade said that floor with paler lines lies behind the palisade. The drawing I was given had already left that out, as E-11 asks, so I corrected the text.
- island-main is gone: `reach` no longer calls the map an island.

## What I am unsure of

- **B-8.** Between the edge of the sea and the new wall lies a small piece of land without floor, and the cliff has a gap behind it. The remark asks for this. It may look unfinished until the decorator puts mangroves there.
- **The boats.** They have no lines, so the two closings look like plain dead ends unless the decorator draws the boats.
- I took it from the remarks that the three ways are shut. I cannot try it in the game.

## Checks

I looked at the preview of the whole map and of the three places. In `svgq.py finish`, lint, reach and doors are OK. It lists 9 drops without a line: all are the boats in L-6 and M-10, which are things and get none. A tenth is at the palisade in G-9, which has its line about 2 yalms off.
''')
