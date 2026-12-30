import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='grove-low-ground':
        e['meant']=True
        e['text']+=" The data agrees: unseen walls run along the deck edges, and the ground below is out of reach."
    if e['id']=='exit-ways':
        e['text']+=" The roads to Windurst Walls (floor-5) and Port Windurst (floor-6) lie in the open and have solid sides, marked data-covered=\"no\" (road-walls-open, road-port-open). The way to East Sarutabaruta is a roofed tunnel past the gate, so its dashed sides are right."
h.append({"id":"small-outcrop","for":["decorator","reviewer"],"meant":True,"text":"The small closed shape west of the Manustery is the top of an outcrop, as on the game map. Nobody has to get onto it.","applies_to":{"box":[900,1188,926,1220]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md';s=open(p).read()
s=s.replace("# Windurst Woods 241/0, cartographer, round r0\n\nNew drawing. There was no feedback and no open finding.\n","""# Windurst Woods 241/0, cartographer

## This run (regeneration ticket, 2026-12-30), round r0
- road-walls-open: done. floor-5, the road to Windurst Walls, has data-covered="no". Its sides are solid and go on from the banks south of it. Its shape is unchanged.
- road-port-open: done. floor-6, the road to Port Windurst, has data-covered="no". Its sides are solid and go on from the banks east of it. Its shape and its end at x 610 are unchanged.
- In the preview both roads were already solid before I set the marks: compose now judges them open by itself. The marks keep it so.
- The way to East Sarutabaruta stays dashed: the texture shows a roofed tunnel there.
- Nothing else in the drawing changed, so F001, F002, F003, F005 and F006 stay as they were.
- Every unseen wall in stops.geojson has a drawn line within about 3 yalm. The drops without one that I listed are mostly hilltops, the lake's shore and buildings; I did not look at each one up close.
- `finish` still lists loose ends, doors and drops. The drawing's lines are the same as in the last run; I did not go through these lists again one by one.

## The run of 2026-12-23, round r0

New drawing. There was no feedback and no open finding.
""",1).replace("## Round r1","## The run of 2026-12-23, round r1")
s=s.replace("## Unsure\n","## Unsure\n- The data has the ground of Dhalmel Farm out of reach, behind unseen walls along the deck. Its walls keep full strength, as before; F-03 could ask for paler ones.\n",1)
open(p,'w').write(s)
