import json
def f(m,role,cell,box,ids,sev,cat,title,text):
    return dict(map="70/%d"%m,role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
same="The five stable maps (70/2 to 70/6) have the same hall with the same counter. 70/2, 70/5 and 70/6 draw it as a counter: a narrow band of paper colour between two rm-s-decoration lines (R-05), as 70/1 does with its counters. "
new=[
f(3,"cartographer","H-8",[981,1059,1040,1113],["wall-1"],"medium","wrong","The counter is drawn as a wall",
 same+"Here wall-1 is a built wall of 3 px instead, so the floor behind the counter looks like a walled-off room with no door. A counter gets no wall line (W-05). Take wall-1 out and leave the floor as it is; the decorator draws the counter in its place (own finding)."),
f(3,"decorator","H-8",[981,1059,1040,1113],[],"medium","missing","The counter is missing from the decor",
 same+"Here the decor has none, and the cartographer's wall-1 stands in its place (own finding: it goes). Draw the counter as on 70/5: paper fill, front and back line in rm-s-decoration, about 4 px deep. Its front runs where wall-1 is now: (1040,1068), (1031,1059), (1027,1059), (1000,1086), (1000,1094), (981,1113); the band lies on the south-east side of it, as the dark band in the texture."),
f(4,"cartographer","H-8",[1014,1014,1088,1030],["wall-1"],"medium","wrong","The counter is drawn as a wall",
 same+"Here wall-1 is a built wall of 3 px instead, in one line with the corridor's wall, so the floor behind the counter looks like a walled-off room with no door. A counter gets no wall line (W-05). Take wall-1 out and leave the floor, the hall's wall wall-t0d06f and the corridor's wall wall-t26522 as they are; the decorator draws the counter in its place (own finding)."),
f(4,"decorator","H-8",[1014,1014,1088,1030],[],"medium","missing","The counter is missing from the decor",
 same+"Here the decor has none, and the cartographer's wall-1 stands in its place (own finding: it goes). Draw the counter as on 70/5: paper fill, front and back line in rm-s-decoration, about 4 px deep. Its front runs where wall-1 is now: (1014,1030), (1014,1018), (1018,1014), (1056,1014), (1060,1018), (1088,1018); the band lies on the inner, south side of it, as the dark band in the texture. End it at the walls."),
f(3,"cartographer","H-8",[951,1010,984,1043],["floor-2"],"low","design","The way out is dashed, on the other four stable maps it is solid",
 "The way to Bastok Mines has dashed sides. The same way out of the same building is solid on 70/2, 70/4, 70/5 and 70/6. Dashes say that rock, a building or a gate lies over the way (E-02). In 3D nothing lies past this door, just as at the one of 70/5. Put data-covered=\"no\" on floor-2, so that its sides are solid and fade out."),
f(7,"cartographer","F-11",[760,1421,1000,1467],["floor-6","floor-7","floor-8","floor-9","floor-10"],"low","design","The five passages to the stables are dashed here and solid on 70/1",
 "The five passages south of the stands are the other ends of the five stairways of 70/1. There their sides are solid (data-covered=\"no\"), here they are dashed, so one passage looks open on one map and covered on the other. In 3D each is a corridor of the same kind as on 70/1, with only its own ceiling over it: no rock and no other building (E-02). Put data-covered=\"no\" on floor-6, floor-7, floor-8, floor-9 and floor-10. Also in: G-11, H-11."),
]
json.dump({"format":"remapster-review-delta/1","summary":"The seven maps fit together: the five passages between 70/1 and 70/7 are there and open on both, the names agree, and no floor is drawn twice. The five stable maps are not yet by one hand: 70/3 and 70/4 draw the counter as a wall. The ways out of 70/3 and 70/7 are dashed where their counterparts are solid.","new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, zone 70 (Chocobo Circuit)

All seven maps were looked at whole beside the game map, the stable maps and the passages also closer and in part in 3D.

**Findings:** six. 70/3 and 70/4 draw the counter of the stable hall as a wall (medium, one finding each for the cartographer and the decorator). The way out of 70/3 and the five passages of 70/7 are dashed, their counterparts solid (low).

## Unsure

- **Dashed or solid.** The corridors have a ceiling of their own. I read E-02 so that this does not count as covered, as 70/1 does. If the editors see it the other way, 70/1 has to change and not 70/7.
- **Which passage meets which.** `passages.json` has none between 70/1 and 70/7. Five ways on each side and the stairs going up say they belong together; the game's data here does not prove it.
- **The two ways south out of the race halls on 70/1** (854,1325 and 1194,1325) have no counterpart on any map. They may lead to the track by a warp. Nothing raised.
- **The one passage in `passages.json`** joins 70/7 to floor in the west that has no map. I took it as floor the game gives no map (F-05).
- **70/7, the north-west and south-west ends:** the game map leaves its lines open there, the finished map closes them. No other map or exit lies there, so nothing raised.

## Seen, not raised

- Two-line exit names are centred on 70/4 and 70/6, and set to the left on 70/2 and 70/3, as the game map has all four.
- Only the exit label of 70/2 has a `link` (230). Links to other maps are not built yet.
- The round platforms in the stables and the hub are drawn on no map, nor on the game map.
""")
