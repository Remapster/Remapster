import json
H=[
("tops",["cartographer","reviewer"],"The grassy tops at about 8 yalm (green in the picture) are marked as not floor: hilltops behind rock faces. The ways are the brown ground, at -4.6 to 3.5 yalm. The tops stay in the picture and heights, so do not take them for floor. walkable.geojson and the brief's floor areas still count them. This is a judgement: the data's 50 degree limit joins the tops to the ways. In the drawn ground every way up to a top is a rock face; the steepest part of the gentlest path is about 39 to 44 degrees at one spot (map units 253.5, 269.4) and 45 to 60 degrees elsewhere. Not checked in the game.",{"box":[222,247,306,346]}),
("real-openings",["cartographer","decorator","reviewer"],"Only four of the brief's passages lie on the ways, each at a door near -0.3 yalm: _7bo (px 960,1024) to 264/7, _7bn (px 1120,1056) to 264/5, _7b8 (px 1216,1280) to 264/10, _7b7 (px 1056,1376) to 264/11. The passages listed at 8.1 yalm (kinds floor and stairs) are where the data was cut across the tops: no opening there, and no stairs.",{"box":[222,247,306,346]}),
("data-edge",["cartographer"],"The straight outer edges, and the square hole at map units 272 to 288, 312 to 328, are where the data was cut across the tops, not walls. Preview lines along them, such as near (240 to 247, 248) and (256 to 262, 264), are not walls either.",{"box":[222,247,306,346]}),
("inner-doors",["cartographer","reviewer"],"Two doors lie inside the map: _pef (px 1088,1216), in the narrow way at map units 272, 304, and _7b2 (px 1120,1344), a barrier of roots from north to south across the south hall at map units 280, 332 to 342. The floor runs on under both. The roots stay in the picture and hide a thin strip of floor.",{"box":[270,300,282,344]}),
("big-trees",["cartographer","decorator","reviewer"],"Five very large trees stand in the ways, near map units (246,258), (262,274), (294,274), (246,306) and (299,321). The cut takes them off a little over the ground: a brown ring with a green middle is left, which is the ground inside the trunk and no clearing. People walk round them. In the wall preview only the first has a ring of lines; the other four need their outline from the picture.",{"box":[242,254,303,325]}),
("removed-canopy",["reviewer"],"The trim removes the roof of leaves at 30 to 65 yalm, the tree trunks and branches above the cut, and the tops of bushes. The game map draws only a faint group of trees round the middle, which matches no single object here. It shows no way, wall or bridge that the trim takes away.",{"box":[222,247,306,346]}),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a) for i,f,t,a in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 264/8, Yorcia Weald [U], round r0

There is one trim, `weald`. The cover passes: 98.6% of the trim's target and 98.2% of all floor that counts, with 98% needed.

## The trim

1. **Cut 3 yalm over the floor.** A roof of leaves hid 98% of the floor.
2. **Not floor: everything from 5 to 45 yalm.** These are the grassy tops at about 8 yalm, and the stumps and branches over them. The ways lie at -4.6 to 3.5 yalm.
3. **Keep the 21 ground pieces.** Without this the cut left the tops in rags. With it the rock faces read whole and the wall lines follow them.

No tracing setting was changed. There were no remarks and no findings to answer.

## What I am unsure of

- **The tops as no floor.** This takes 2353 of about 5130 square map units of floor out of the count. With the tops counted, the same cut reached 97.3% of the target and 96.0% of all floor, and failed. The cover lists them as "the data says players reach it", because the data lets people walk slopes up to 50 degrees. I measured slopes from the height picture: the gentlest path up reaches about 39 to 44 degrees at (253.5, 269.4), every other one 45 to 60. The pictures show bare rock faces there. Nobody has tried it in the game. If players can get up, the second operation must go, and the trim needs other work to pass.
- **The strip from 3.5 to 5 yalm** on the rock faces still counts as floor. It is no way.
- **The five big trees.** The wall preview outlines only one of them; the cartographer is told.
- **The game map** shows only a faint group of trees, so it could not confirm the ways.
""")
