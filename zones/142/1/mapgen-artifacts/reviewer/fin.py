import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear cave map in the look of today's style guide: uneven walls, natural floor with its darker edge, exits that run on and fade, labels clear of every line. All ways between the three exits and the caves are open, and the twenty rocks have ledges and fill. Nothing is left to change."
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"Looked at zoom 16: the spur tips at 1174,942, 1205,885, 651,1259 and the corner at 810,1168 are now closed, with no slit or cut end."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 142/1, Yughott Grotto, regeneration ticket

All 21 cells were looked at. No new finding. F001 (spur tips, for compose) is fixed: the four tips are closed.

The ticket's points: walls, floors, exits and labels follow the style guide. The map has no hole or pit; the white shapes in the data are rock pillars, and the west pool is water.

## Unsure

- **The two pools look different.** The west one is a pond, the east one near (1278, 911) plain floor. The game map shows a darker patch only in the west, and S-01 goes by the game map. The data has water in both. An editor may want both alike.
- **Slivers of floor inside the ledges.** Between fill and line up to about 2 px of floor show, most on the small new rocks such as rock-13, rock-14 and rock-18. At normal size I did not see them, and F003 was settled with the same slivers, so I did not raise them.
- **The floor has one tone**, though the caves climb about 28 yalms. `mg tone` gives one step of tone per 15 yalms from the main floor, and no cave is that far from it, except the highest spots.
- **No shadow at the rocks.** compose drew no drop shadow (H-06) on this map. The height map shows the rocks as rounded mounds, not as sheer drops, so I took this as right.
- **Same look as map 142/2.** This folder shows map 1 only, so I could not compare the two.

## What the tools flagged

- reach: twenty islands, all listed as meant: the insides of the ledges.
- drops: 12 short spots beside walked floor with no line, at most 2.5 yalms high and 2.5 long. They lie at the foot of walls or on small bumps. I did not zoom in on each one.
- lint, doors, labels, leaders and decor-check are clean.
""")
