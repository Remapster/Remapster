import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='water-extent':
        e['applies_to']['box']=[800,310,1290,1034]
        e['text']="The water covers the harbour the game map colours. It is drawn about 36 px past that area to the west, 74 px to the north and, north of y 640, 36 px to the east (remark harbour-water-east), so that compose's fade ends near the game map's edge and the pier's north end still lies in water. It is not taken on to the edge of the map, as the game map shows no open sea there."
h.append({"applies_to":{"box":[1200,596,1290,694]},"for":["reviewer","editor"],"id":"water-wall-top","text":"A pale patch is left in the water at the top of the hall's east wall, about x 1205 to 1254, y 600 to 690. water.docks has exactly the shape that remark harbour-water-east gives; compose fades it round the inner corner at (1254, 640) too. Filling the patch needs either some water east of the wall below y 640, which the remark rules out, or a fade in compose that leaves this corner alone. Which of the two is wanted?"})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F005","reply":"partly","text":"North of y 640 the east edge of water.docks is now at x 1290, as remark harbour-water-east says; beside the wall it stays at x 1254. From y 384 to about 600 the water now keeps its colour to about x 1225 and fades out near x 1285. Still open: a pale patch at the top of wall-tda7c3, about x 1205 to 1254, y 600 to 690, because compose also fades round the corner at (1254, 640). The remark allows no water east of the wall, so I left it; see handoff water-wall-top. Airship Docks stays where it is, as the remark says; the label check finds it clear.","changed":["water.docks"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
a,b=s.split("## By hand, 2026-12-27",1)
new="""## This round, 2026-12-31

- Remark harbour-water-east: done as written. The water's east edge is at x 1290 from y 310 to 640, and at x 1254 beside the wall. "Airship Docks" has not moved.
- Remark cargo-b-dot: done. The dot is at (1048, 1152), about 13 px from the nearest walls. The name, the level part of the leader and its bend are where they were.
- Remark ships: the airship was there already and is unchanged.
- Finding F005: partly. The water north of the wall is right now, but a pale patch is left at the top of the wall, about x 1205 to 1254, y 600 to 690. The fade that compose adds also goes round the corner at (1254, 640). Filling it needs water east of the wall, which the remark rules out, or a change in compose. The handoff asks which (water-wall-top).

Nothing else was changed.

"""
b=b.replace("There were no remarks and no findings to answer.\n\n","")
b=b.replace("## Unsure\n\n","## Unsure\n\n- The pale patch at the top of the hall's east wall, see above.\n").replace("fade in the north and west.","fade in the north, west and north-east.")
open(p,'w').write(a+new+"## By hand, 2026-12-27"+b)
