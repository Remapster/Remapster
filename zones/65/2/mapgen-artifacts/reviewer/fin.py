import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is sound and all 19 cells are clean but for one small blemish of tone. The tunnel end in I-6 is closed by a wall and both red arrows are smaller and cross their ledges squarely, as the remarks ask. Nothing is left for the cartographer or the decorator."
d["remarks"]={"cartographer:i6-tunnel-ends":"followed: wall-1 closes the end at x = 1152 from y 730 to 742 in the natural class, floor-2 is gone, the door _1t0 is open, and no name, arrow or sign stands there",
"decorator:arrows-across-ledge":"followed: both arrows are smaller and cross their ledges about square at (992, 927) and (1118, 925), tails on the high side, whole heads on the low side, clear of ledges and walls",
"reviewer:tunnel-end-i6":"followed: the closed end is not raised, and no label or link is asked for"}
d["new"]=[{"role":"compose","cell":"J-6/b3","box":[1240,775,1257,800],"ids":["floor-1"],"severity":"low","category":"design",
"title":"Light slivers along both walls where the climb changes tone",
"text":"At the south end of the climb the middle of the way goes from shade to shade, but a strip about 1 to 2 px wide along each wall keeps the lighter tone farther down and then stops with a hard edge, at about (1243, 790) in the west and (1254, 791) in the east. It shows only close up. Right: each shade reaches from wall to wall (H-02)."}]
d["changes"]=[{"id":"F005","status":"open","why":"The brief now lists the point (1127, 678) as an exit to 65/1, 'Mahogany Door', set by hand and not exact. The nearest floor is the dead end at (1140, 672), closed in the texture and height maps, so the drawing follows the data. An editor has to say whether the door is at that dead end; if so, its wall needs an opening (E-01)."},
{"id":"F008","status":"fixed","why":"The floor now gets lighter in steps up the climb through J-6, and the chambers in I-5 and I-6 are the lightest. Small slivers along the walls there are a new finding of their own."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
