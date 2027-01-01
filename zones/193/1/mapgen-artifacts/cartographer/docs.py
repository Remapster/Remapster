import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['middle-pool']['text']="The floor is cut out for the middle pool, with its shallow west arm. In this run the cut was redrawn with a rounded north-west corner and an uneven, rounded south side, same size and place. Decorator: lay the water and shore along the new cut in floor-2; the old shore no longer fits it. The east wall stands at the outer rim of the rock: the bank between water and wall is only 2 to 3 px wide, so the water can run up to the wall."
d['pillars']['text']="The four small closed lines are free-standing rock, not holes: three pillars from floor to ceiling, and at (919, 927) a rock column about 6 to 7 yalms high (wall-3, new in this run). People walk round each, also between the column and the wall to its south-east. The game map does not draw them."
d['pillars']['applies_to']['box']=[840,882,926,948]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F001","reply":"fixed","text":"The cut in floor-2 keeps its size and place. Its north-west corner now runs in a slanting curve from (939, 893) to (953, 878), and the south side is a shallow, uneven bow with its lowest point at (950, 916). The narrow west arm stays, with softer corners. The water and shore have to be laid along the new cut by the decorator.","changed":["floor-2"]},
{"id":"F003","reply":"fixed","text":"Both sides of floor-8 run on to the south-east: the east one to (895, 1115), about 36 px from the cut, the west one to (878, 1124), about 43 px. They end level to about 4 px, measured along the way. In the preview both walls fade out straight and the hook is gone.","changed":["floor-8"]}
],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("There were no remarks and no findings.","""This run is for the regeneration ticket of 2026-12-31. Only the three spots it names were changed; the rest of the drawing is as it was.

## Remark and findings

- **ticket-2026-12-31, F001, middle pool (G-7):** done. The north-west corner and the south side of the cut in `floor-2` are rounded and slightly uneven, same size and place. The decorator has to lay water and shore along it.
- **ticket-2026-12-31, F003, southern passage (G-9):** done. Both sides of `floor-8` run on to the south-east, 36 and 43 px long, and fade out straight in the preview.
- **Rock column at (919, 927) (G-7), from the ticket's reason:** outlined as `wall-3`, with its floor taken out. The 3D view shows floor all round it, also between it and the wall, so it was not joined to the wall.""")
r=r.replace("- Three rock pillars in the middle cave.","- Three rock pillars and one rock column in the middle cave.")
r=r.replace("## Unsure\n","""## Unsure

- Smaller stalagmites near the column have no outline: at about (906, 909), (905, 881) and (929, 890). The height map shows tips of about 3 yalms on the first two and 1.4 on the third, but it has gaps there. The first is about 11 px long and 7 px wide, so it is close to the 10 px from which a free rock gets an outline. The ticket does not name them, so I left them.
- The drops check lists 11 drops beside walked floor with no line, the tallest 1.4 yalm. I did not look at them again in this run.
- The last stretch of both sides of the south passage follows the direction of the way, not a measured edge.
""")
open('out/report.md','w').write(r)
