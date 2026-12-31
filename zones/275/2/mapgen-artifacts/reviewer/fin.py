import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["H-11"]="east side of the shaft, brown right up to its line; clean"
d["coverage"]["H-12"]="southeast corner of the shaft closed; clean"
d["coverage"]["H-6"]="corridor joins the hall cleanly at both corners; small darker tone patch at (1016, 758), raised for compose"
d["summary"]="All the changed remarks are on the map: the four piers of the square hall, the root as one closed outline with bare paper, and the lift shaft as a brown pit at the end of the south corridor. All five passages are open and every corridor joins its hall or chamber. The only blemish is a small tone patch in the northeast corridor, for compose."
d["remarks"]={
"cartographer:wall-blocks-in-halls":"followed: the four points have their tips at (992, 1079), (992, 1154), (955, 1116) and (1030, 1116), the floor follows them, and the doorways are open",
"cartographer:root-outline":"followed: wall-1 has the eight points of the remark, floor-5 is cut out inside it, no hole or pit mark, floor all round",
"cartographer:lift-shaft-pit":"followed: wall-2 is the closed square 821 to 971, 1330 to 1480 with data-pit, filled brown; floor-23 is gone; no lift, name or arrow",
"decorator:old-root-shape-out":"followed: great-root is gone from decor.svg and nothing stands in its place",
"reviewer:root-outline":"followed: the outline is as described, not raised",
"reviewer:lift-shaft-pit":"followed: the brown square at the corridor's end is as described, not raised"}
d["new"]=[{"role":"compose","cell":"H-6/b2","box":[1012,756,1020,761],"ids":["tone.light"],"severity":"low","category":"correctness",
"title":"A small darker block in the tone of the northeast corridor",
"text":"Along the north wall of the corridor, from about (1013, 756) to (1019, 760), a small square is darker than the floor beside it, and its west side is a hard edge. The floor there slopes evenly from 178 yalms at x 1001 to 175 at x 1017. The height map has a narrow raised trim along the wall (about 3 yalms over the floor up to x 1008, broken after that), which is probably what the tone picks up. Right: the tone runs across the whole width of the corridor in even steps down the slope, without the block."}]
d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
