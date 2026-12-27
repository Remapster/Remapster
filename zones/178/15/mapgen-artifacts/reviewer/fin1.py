import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean but for the spiral room. Opening the passage to 178/1, as F001 asked, made it worse: the low way now seems to run level onto the top of the ramp, 12 yalms higher. The line of r0 belongs back. The arrow to The Celestial Nexus is right now."
d['changes']=[
{"id":"F001","status":"withdrawn","why":"I was wrong to ask for this. The cartographer did it as asked, and the result shows that the reason given for the line was good: without it, a 12 yalm drop has no line and the low way seems to lead onto the top of the ramp. The game map draws the line too. The new finding on ledge-tec311 asks for it back."},
{"id":"F002","status":"open","why":"The end of the low way is as before: a hard seam at x 1024 and both walls cut off square."},
{"id":"F003","status":"fixed","why":"The arrow starts at about (1028, 874), just past the open end, and goes up between the wall's end and the round room to the label. It touches no line."}]
d['new']=[{"role":"cartographer","cell":"H-8/b3","box":[988,1028,1030,1074],"ids":["ledge-tec311","floor-5","floor-8"],"severity":"medium","category":"missing",
"title":"The 12 yalm drop at the top of the ramp has no line",
"text":"This comes from my own F001, which I withdraw. With floor-8 in place of the line, the pale floor at the top of the ramp (-36) meets the low floor (-48) along a bare edge from (990, 1042) to (1013, 1072). A player coming down the low way would walk straight on to the top of the ramp, but has to go round it from its foot at the west. The piece also takes away low floor that people walk on. W-05 asks for a line at every such drop, and the game map draws one here. Right is what you had in r0: ledge-tec311 as M1024,1031 L1024,1069 A19 19 0 1 1 1005,1088, floor-5 whole again up to x 1024 (its r0 path), and no floor-8. Put the handoff passage-178-1 back to its r0 reason as well. That the line then stands across the passage, against the letter of E-01, goes to the editors as a question in my report; it needs nothing more from you."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of 178/15, The Shrine of Ru'Avitau

All 11 cells of this review are looked at. F003 is fixed, F002 (compose, low) is as it was, F001 is withdrawn, and one new medium finding asks for the r0 line back.

## Question for the editors

**May a line stand across the passage to 178/1, at (1024, 1051)?** The passage leaves the top of the spiral ramp and runs on right over the low floor, 12 yalms below.

- With the line, as in r0 and on the game map, the drop is clear, but the passage looks closed (E-01).
- Without it, as now, the passage is open, but the low way seems to lead level onto the top of the ramp.

I asked for the second in F001 and was wrong: seen on the map, it misleads more. I now ask the cartographer for the line. If you want the passage open, that has to come as feedback.

## Unsure

- The four alcoves stay filled as water, as in r0: the game map and the data's flag speak for it, the 3D view shows only a dark floor.
""")
