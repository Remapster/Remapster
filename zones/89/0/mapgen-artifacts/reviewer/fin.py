import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The three shut gates have their marks as R-03 asks, and the three red arrows in the streams are at their places; nothing was lost in this run. All exits are open and the map reads as the game map does. One older fault is new to this review: the neck west of Skyrend is drawn open, though a row of boulders closes it."
d['remarks']={"decorator:ticket-2026-12-31":"followed: in mg view the gates _2h0, _2h1 and _2h2 each stand shut from wall to wall, and each has two thin plain lines 2.5 px apart with walls and floor running on. The second gate in each gate house is raised and rightly has none, as has the hut's door _2h3.",
"decorator:stream-drops":"followed: the three arrows stand at 954,790, 753,1316 and 731,1460 with the directions and sizes the remark gives."}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
