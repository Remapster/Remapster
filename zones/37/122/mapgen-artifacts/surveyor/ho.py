import json
O='out/'
W=[205,313,243,348]; E=[269,313,307,348]; B=[205,313,307,348]
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
c,r='cartographer','reviewer'
json.dump([
 e("hexagon-no-lines",[c,r],"The two hexagonal teleporter halls have no traced outer wall line and no line round most of the shaft edge. Other tracing settings and higher cuts did not bring one. Draw both from the halls picture: the outer edge of the pale floor, and the edge of the dark shaft. The two halls have the same shape, 64 map units apart.",B),
 e("ring-invisible-floor",[c,r],"Between the two rails and inside the ring, the data has floor at about 161 to 162.4 yalms, level with the ring, but no drawn surface: the picture shows the dark shaft there. By the floor data this is the way from the hall onto the ring. It is floor over the shaft, not a hole. The cover counts it as visible, and its list of floor no picture shows names it too, for this reason.",B),
 e("shaft-bottoms",[c,r],"The shafts trim shows what lies under the rings. The data has one flat square floor there, at 140 yalms in the west and 156 in the east, with nothing drawn at that height: the visible bottom is a funnel 1 to 9 yalms lower. It looks like a plane that catches a fall, but the data does not say so. I found no stairs or ramp down to it in the pictures. Whether it is drawn as floor or as a dark shaft is open.",B),
 e("shaft-corners",[r],"The corners of those square floors lie outside the shaft walls, where nothing is drawn, so no picture can show them. The target of the shafts trim leaves them out. They are not marked as not floor, and still count as missing in the overall cover.",B),
 e("wall-tops-not-floor",[r],"Marked as not floor: the tops of walls and gate frames and the sills of the high windows (168 yalms and up), and the tips of the six fins round the rings (167.5). They lie 2 to 20 yalms over the floor beside them, and I saw no way up.",[120,155,392,355]),
 e("dark-niches",[c],"The four small dark squares beside the middle chambers, at about (237,241), (237,279), (275,241) and (275,279), are drawn geometry with no floor data. They get wall lines in the preview; they are no rooms people enter by the data.",[232,234,280,286]),
 e("no-game-map",[r],"There is no game map of this map, so no shape of it can have been removed. The trims take away ceilings, vaults, the upper walls and the upper parts of the fins.",[120,155,392,355])
],open(O+'handoff.json','w'),indent=1)
open(O+'report.md','w').write('''# Survey of Temenos, map 37/122, round r0

There is no game map, no feedback and no finding for this map. The trims rest on the data and the pictures.

## Trims

| trim | shows | visible |
|---|---|---|
| `halls` | all chambers and corridors, and the two teleporter halls with ring and rails | 99.7% |
| `shafts` | the bottoms of the two shafts under the rings | 98.3% of its target |

All floor together: 98.1%. The cover passes, by a small margin.

- `halls` cuts everything more than 1.8 yalms over the floor. At 2.2 yalms the overall cover was 97.8% and failed.
- `shafts` is a trim of its own because its floor (140 and 156 yalms) lies under the ring (162).

## What the figures leave out

- **Not floor:** wall tops, gate-frame tops and high window sills from 168 yalms up (218 square map units), and the tips of six fins (60). Without these marks the overall cover would be lower.
- **Shaft corners:** the target of `shafts` follows the inside of the shaft walls. The data's square floor reaches past them, and nothing is drawn there. With the whole square as target the trim showed 70%. The corners still count as missing in the overall 98.1%.

## Unsure

- Whether the shaft bottoms are floor people get to. They look like planes that catch a fall. If an editor says they are not floor, `shafts` can go.
- The floor between the rails and inside the ring has no drawn surface. I take it for the way onto the ring, from the floor data alone.
- The two hexagonal halls have no traced outer wall line. Four tracing settings and three higher cuts changed nothing there; the cartographer has to draw them.
- The cover calls about 251 square map units of the floor in `halls` unreached. I did not find out which floor that is.
''')
