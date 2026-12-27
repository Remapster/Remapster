import json
D,R="decorator","reviewer"
H=json.load(open('out/handoff.json'))
H=[h for h in H if h['id']!='tunnels-paper']
B={h['id']:h for h in H}
def new(i,f,t,b,**k): H.append({"id":i,"for":f,"text":t,"applies_to":{"box":b},**k})
new("tunnels-open",[D,R],"The ways between the north and south canyons run through rock, but the game map draws them as openly as the canyon. So by E-08 they are no covered ways: they have natural floor and solid walls now. In the last run they had the colour of the land and thin sides.",[736,864,1250,1186])
new("drop-holes",[D,R],"Three small holes, (992,928), (864,992) and (1120,1056), one in each round chamber, by the markers drop_d, drop_e and drop_f. People fall through them to 145/15. The walked floor has a gap of 3.7 yalm there; the 3D view of 145/15 shows a shaft reaching up at each, and the ground below. Grass hides them in the ground picture, and the game map does not draw them. They are drawn at their true size. No red arrow (W-11).",[838,908,1144,1088])
B['central-pit'].update(text="North-east part (wall-10): a pit about 3 yalm deep, marked data-pit, so compose fills it brown; draw no water in it. South-west part: a rock about 8 yalm high, no floor. Unsure: the data flags the bottom of the pit as water. The game map shows plain ground and the 3D view no water surface, but that view shows none in the pool at (1451,1562) either. If it is water, take off the mark and give it to the decorator as a pond.")
B['den-pools'].update({"for":[D,R],"text":"Pool in the dead end. The floor is cut out and has no edge line now: pond edges inside the floor are the decorator's (S-04). Without water drawn here a pale gap stays. The game map colours only the east pool, at (1451,1562); this one has the same shape, depth and water flag."})
B['den-pool-east'].update({"for":[D,R],"text":"The pool the game map colours green. The floor is cut out and has no edge line now: the water and its edge are the decorator's (S-04)."})
B['middle-passage']['text']+=" Its sides are set to solid (data-covered no), as at the other two passages and on the game map."
for n,b in (("a",[882,1347,902,1367]),("b",[1227,1245,1249,1267]),("c",[1286,1431,1308,1453]),("d",[1380,1430,1402,1452]),("e",[852,1445,872,1465]),("f",[1066,1752,1080,1766])):
    new("closed-"+n,[R],"Closed on purpose, nobody gets in: see huts.",b,meant=True)
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Giddeus, map 145/1, round r0

A regeneration run: the drawing brought to the style guide of today. There were no remarks and no open findings for me. The outline of the canyons and camps is that of the last run.

## What I changed

- Tunnels: natural floor and solid walls, in place of the colour of the land and thin sides. The game map shows them openly, so they are no covered ways (E-08). The three passages to 145/15 follow them, all with solid sides that fade out.
- Three holes added, at (992,928), (864,992) and (1120,1056): people drop through them to 145/15 (W-11). The last run had missed them.
- The pit in the central camp, at (930,1312), is one closed line with the pit mark (W-12). It was an opening with a thin water edge. The rock beside it keeps its own line.
- The edge lines of the two pools in the dead ends are gone: they are the decorator's now (S-04).
- The styles in the file are those of today's tokens.

## Left as it was, on purpose

- Both exits, the two ledges, the five huts, the block in the south camp, the stone bridge and its channel.
- The edge of the narrow shelf at the foot of most cliffs, about 3 yalm high: the wall stands for both.
- Channels in the north camps and small puddles: plain floor, as on the game map.
- Labels: they are the decorator's.

## Unsure

- Whether the central pit is dry. The data flags its bottom as water; the game map and the 3D view show none, but the 3D view shows none in the known pool at (1451,1562) either.
- Whether the pool at (683,1498) should show water. The game map has none there, but its shape, depth and flag are those of the known pool.
- The holes are 6 px wide, their true size, and small at normal zoom.

## Checks

CHECKS
""")
