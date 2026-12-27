import json
D=["decorator","reviewer"];R=["reviewer"]
def e(i,f,t,box,meant=False):
    x={"id":i,"for":f,"text":t,"applies_to":{"box":box}}
    if meant:x["meant"]=True
    return x
rim="The lower ground round this platform is drawn as natural floor. Nobody walks on it; the platform edge above it is a drop. The game map draws the same ring."
H=[e("rim-auction",D,rim,[548,862,680,1026],True),
e("rim-quay",D,rim,[842,820,1000,1026],True),
e("rim-middle",D,rim,[926,1070,1092,1240],True),
e("rim-east",D,rim,[1150,1110,1320,1242],True),
e("rim-south",D,rim,[1014,1270,1182,1438],True),
e("gold-huts",D,"The game map fills all seven huts (rooms 505 to 511) with gold, so none has a room outline or a door opening here (R-06). Take the gold shapes from the game map. The same goes for the agency house (928,876), the auction hut (580,892) and the hut by the Village Gate (764,1132).",[940,912,1308,1424]),
e("back-floor",R,"The floor pieces the brief lists behind doors _6y0 and _6y1 are part of the open north-east platform, on the game map too. They are floor there, not rooms.",[1086,928,1114,1044]),
e("northeast-levels",D,"The north-east platform, its ramps and the walkway to the middle platform are floor-L1 over the ground at 8.5. That ground ends in a drop to the ground of the middle clearing; its line is dashed under the walkway.",[1010,898,1196,1092]),
e("pier-gap",D,"A gap of 3 px, with water in it, parts the west pier from the quay. It is drawn as one wall line, open at its south end where people cross.",[876,832,884,924]),
e("closed-tunnel",D,"This tunnel leaves the auction by a stair and ends in the rock. Nobody reaches it and the game map leaves it out. A rope fence stands before the stair, so the rock line of the clearing runs across the mouth (wall-23) and the tunnel behind has paler lines (F-03).",[520,1003,590,1058],True),
e("gate-palisade",D,"The two built lines are the Village Gate's palisade; the gateway between them, x 783 to 805, is open. The game map draws only the east one. The west one runs from the rock to the gate post, partly under the lookout.",[750,1148,836,1158]),
e("east-landing",D,"The landing at 12.9 lies 1.1 yalm under the platform at 14, so its edge has a line. The opening at 1197 to 1210 is a short stair. A second small step, about 4 px, at (1214,1145) is not opened.",[1176,1125,1218,1154]),
e("stairs",["decorator"],"Stairs seen in the pictures, left as plain floor: the long flight from the quay to the village at x 861 to 880, y 964 to 1022, across the climb from north to south; the landing's stair at (1204,1147); the porch steps before each hut are under the gold.",[861,964,880,1022]),
e("shore",D,"The coast runs on under the quay in the data. It is left out there, as on the game map. The four small outlines in the sea are the rocks the game map draws: leave the water out of them. Put water up to the coast line and the edges of the quay and piers.",[576,576,1344,940])]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Kazham, round r1: walls and floors

No remarks were open. Two findings, both fixed:
- F001: the rock line of the auction clearing now runs across the mouth of the closed tunnel (wall-23). The paler tunnel behind it stays.
- F003: the west half of the Village Gate's palisade is drawn (wall-24), with the gateway open from x 783 to 805.

Nothing else changed.

## Drawn
- Five platforms with straight built edges, each in its clearing with an uneven natural edge, as on the game map; the quay with its two piers; the village clearing; the coast with the four rocks the game map shows.
- Six tunnels as covered ways, and the exit to Yuhtunga Jungle as an open path that fades out. compose judged that path covered; the 3D view shows open sky and the game map draws solid sides, so it is set to not covered.

## Moved or left out on purpose
- No room outlines: the game map fills all seven huts with gold (R-06).
- The stepped south-east edge of the quay is one slanting line. Small notches in the planks are gone.
- The airship, its cabin, the moored boat, stalls, counters and fences have no line. The palisade of the Village Gate is drawn.
- The coast under the quay is not drawn.
- The east clearing's outer edge lies up to 4 px further out than the traced line, so that it stays clear of the platform.

## Unsure
- The line round the east landing: the step is 1.1 yalm, just over the climb.
- The dashes under the walkway between the north-east and middle platforms are short, about 17 px.
- `reach` lists the ground round the platforms as islands; they are marked as meant. The other drops still listed are huts, stalls and furniture.
""")

json.dump([{"id":"F001","reply":"fixed","text":"The 3D view shows the rope fence and the roots. A natural wall line now closes the mouth from 567,1022 to 585,1024, joined to the lines on both sides. The stub's floor and the paler tunnel stay.","changed":["wall-23"]},
{"id":"F003","reply":"fixed","text":"The 3D view shows the palisade west of the gateway. A built line now runs from the rock wall at 754,1153 to the west post at 783,1153. The gateway stays open from 783 to 805.","changed":["wall-24"]}],open('out/replies.json','w'),indent=1)
