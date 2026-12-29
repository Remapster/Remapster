import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The eight ramps in the Galesmouth now have natural lines that bend with them and taper at the foot, and every one is open from the ledge down. The way under Drogaroga's Spine at I-8 can be seen. Only one small blemish is left there."
d["changes"]=[
{"id":"F001","status":"fixed","why":"wall-110 to wall-125 are rm-s-wall with round turns, and all 16 free ends run to a point; they still meet their ledges, and svgq.py reach finds every ramp open."},
{"id":"F002","status":"fixed","why":"spine.way.west and spine.way.east show the two sides of the way over the bone, in line with the opening in the ledge and the east side of the ramp; the bone keeps its shape. What reach still prints there are the bone's own lines, which run more than 20 yalm above the way: the handoff spine-way is right."}]
d["new"]=[{"role":"decorator","cell":"I-8/b2","box":[1137,997,1146,1004],"ids":["spine.way.west","spine.way.east"],"severity":"low","category":"design",
"title":"Two dashes of the way under the Spine lie in the open",
"text":"The northern dash of spine.way.west and of spine.way.east lies at y 998 to 1003, on open ground north of spine.bone, where nothing covers the way. Dashes mean that something covers the line (L-05), so there they look like two loose ticks. Right: begin the dashed sides at the bone's north line (about y 1005) and leave the ground north of it plain; the dashes inside the bone stay."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
