import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The twelve rocks in the caves now have closed ledges and a rock fill, in the place the data gives them. Every way from the three exits through the caves is still open. Only the blemish at the spur tips, for compose, is left."
d["coverage"]["F-10"]="bend between the west and the pool cave, unchanged and open; clean"
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"open","why":"The spur tips look as before: the cut, open ends at 1174,942, 1205,885, 651,1259 and 810,1168 are still there. It is for compose, and no role was asked to change it."},
{"id":"F002","status":"fixed","why":"All eleven rocks listed have a closed ledge, and ledge-t0e864 is closed round the long rock. The boxes fit the ones in the finding, and there is floor to walk on round each. The pool at 1258,902-1299,925 has no ledge, as asked. reach lists twelve islands: they are the insides of these ledges."},
{"id":"F003","status":"fixed","why":"All twelve rocks are filled with rm-f-rock inside their ledges, and the wall pillars have no fill. Slivers of floor up to about 1.5 px wide show between fill and ledge in places, such as rock-1 and rock-long; they do not show at normal size."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review of 142/1, Yughott Grotto, after the zone review

The 17 cells of this review were looked at. F002 and F003 are fixed: twelve rocks have closed ledges and a rock fill. F001, low and for compose, is still open. There is no new finding.

## Unsure

- **Same look as map 142/2.** This folder shows map 1 only, so I could not compare the rocks with those of map 2. I judged them by the text of F002 and F003.
- **Slivers of floor inside the ledges.** Up to about 1.5 px show between fill and line, because the fill lies over the line and the line is uneven. I took them as too small to raise.
- **The two pools still look different.** The west one is a pond, the east one near (1278, 911) plain floor, as the game map has it. An editor may want both alike.
- **The floor has one tone**, though the caves climb about 28 yalms. I took this as the rule for a map with little height.

## What the tools flagged

- reach: twelve islands, all of them the insides of the new ledges. The three exits are reached.
- drops: the same 14 short spots as in the last review, at most 2.7 yalms high. I did not zoom in on each one.
- lint, doors, labels, leaders and decor-check are clean.
""")
