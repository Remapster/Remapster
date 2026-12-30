import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-10']="unchanged, clean"
d['summary']="All three findings are fixed: the four long ledges have their red one-way arrows, the leader of Outpost keeps clear of the rock, and the northwest ledge follows its drop to the end. Nothing new was found. The three Horutoto towers are the stencil tower-horutoto with no floor in them."
d['remarks']={}
d['new']=[]
d['changes']=[
{"id":"F003","status":"fixed","why":"The upright part of the leader runs at x 1061, about 11 px from the rock wall-32 and clear of the road beside it. The name moved with it and still stands on free paper."},
{"id":"F004","status":"fixed","why":"Each of the four ledges has one red arrow across its edge: south in G-9, F-5 and I-7, east in H-7. The pass in G-9 now reads as a way down. The two spots that differ from mine lie within the drops of stops.geojson, which is better. All keep clear of roads, rocks and palms."},
{"id":"F005","status":"fixed","why":"The ledge runs along the face, turns north at (850, 686) and ends in a point at (851, 679), where the drop ends in the height map. The slope east of it stays open."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("# Review r0, West Sarutabaruta (115/0), regeneration","# Review r1, West Sarutabaruta (115/0), regeneration")
a=r.index("All 85 cells"); b=r.index("## Routes")
r=r[:a]+"The 35 cells of this review were looked at. F003, F004 and F005 are fixed, and there is no new finding. The ticket's request is met: the three Horutoto towers are the stencil tower-horutoto, with no walkable floor drawn in them.\n\n"+r[b:]
for o,n in [("The leader of Outpost brushes a rock in H-5: raised, low.","The leader of Outpost brushed a rock in H-5: fixed (F003)."),
("Its ledge has no arrow: raised. The ledge also stops short in G-5: raised, low.","Its ledge now has a red arrow (F004) and runs to the end of its drop in G-5 (F005)."),
("The ledge shuts the pass, though people can jump down: raised, medium.","The ledge crosses the pass, and its red arrow now shows the way down (F004)."),
("An editor may want them tried first.","An editor may want them tried; the arrows are drawn now.")]:
  assert o in r,o; r=r.replace(o,n)
r=r.replace("Inner Horutoto Ruins and Outpost cross a road besides one cliff.","Inner Horutoto Ruins and Outpost cross a road besides one cliff; Outpost does so near the road's bend, which reads clearly.")
open('out/report.md','w').write(r)
