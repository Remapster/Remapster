import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is now drawn as built: laid floor, straight corridors with cut corners, round halls and small rooms as crosses. Every way and door is open and the walls join. The three open findings are fixed and nothing new was found."
d['coverage'].update({
"I-9":"south-east arc of the middle hall is closed; the passage to 177/1 is open, its walls and floor fade out, no sliver of paper left",
"H-10":"west half of the stairs, lines evenly fanned and ending at the walls; the walls lie close to the traced ones; the way in is open",
"I-10":"east half of the stairs up to the passage, lines even, corners cut and joined, no wall across the way"})
d['changes']=[
{"id":"F001","status":"fixed","why":"The stair lines are fanned anew with about 4 to 5 px between them at the inner wall; no dark patch is left in either bend, and they meet the new walls. The slight slant on the straight sides is fine."},
{"id":"F002","status":"fixed","why":"The passage has straight walls now and its floor runs right up to them; at zoom 14 no paper shows at (1167, 1210) or on the west side."},
{"id":"F003","status":"fixed","why":"All floor, the way past the passage too, is laid floor and all walls are built: straight corridors with cut corners, round halls without half columns, small rooms as straight crosses. The tiled disc is gone, _mxq has its two short walls and stays open 20 px, and every other door and the passage are open."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review of map 177/6 after the zone review (loop 2, r0)

F001, F002 and F003 are fixed. No new findings.

Unsure of:

- **Likeness to the other maps of the palace (F003).** This folder holds map 177/6 only. I judged F003 by its text and did not compare the drawing with 177/2; the zone reviewer has to.
- **Built or natural.** In r0 I passed the natural walls and ground. The zone review saw the tile bands and carved doors on the other maps, so I follow it.
- **Necks of the four small rooms.** Each has a jog of 3 px, small enough to leave out by W-07. It shows the door's true width (R-06), so I raise nothing.
- **lint.** It calls wall-1 and wall-2 stubs. They are the frame of the gate _mxq, as F003 asks.
""")
