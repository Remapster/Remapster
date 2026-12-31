import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='tunnel-steps']
h.append({"id":"tunnel-steps","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1126,834,1214,916]},
"text":"The remark steps-ledges is done: ledge-123 to ledge-126 are four rock faces of about 2 yalm, each across the whole tunnel, with flat ground between them. The low side is the east side of each; people get down and never back up. The thin stair lines that lay here go, and the tunnel needs its red arrow, from west to east. The game map shows the tunnel open. The ground between the ledges and the caves to the west are cut off by lines on purpose: people reach the west by the crossings and drop out here."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("# Cartographer's report, map 176/4, rounds r0 to r2\n","""# Cartographer's report, map 176/4

## Regeneration run of 2026-12-31, round r0
- Remark steps-ledges, done: four natural ledges across the tunnel in I-7, ledge-123 to ledge-126, on the points of the remark. The height map and the simulated drops agree with it: four falls of about 2 yalm, the low side in the east.
- The two tunnel walls and the floor's edge got a point where each ledge ends, so that they meet exactly. This moved the edge by up to 1.4 px. Nothing else in the drawing changed.
- The stair lines and the red arrow are the decorator's; the handoff tunnel-steps tells them.
- The single drops svgq still lists, nine of 1.1 to 1.5 yalm and at most 2.3 yalm long, stay without a line.
- Unsure: nothing new. The older points below still hold.

# The run of 2026-12-27, rounds r0 to r2
""",1).replace("No remarks came with any round.","No remarks came with any round of that run.")
open(p,'w').write(s)
