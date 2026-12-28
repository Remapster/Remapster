import json
p="out/handoff.json";h=json.load(open(p))
h=[x for x in h if x["id"] not in("east-gate","west-gate")]
h+=[{"id":"east-gate","for":["cartographer","reviewer"],"text":"The niche in the middle of the east hall's east wall looks like a closed gate, with its floor going on to x 399 at the hall's height (-70). A 'zone' marker of the brief lies just behind it, at (406.8,263.5), so it is probably a way out, though the brief lists no exit. This is a guess from the marker and the look. The game map draws no way on there.","applies_to":{"box":[393,257,400,269]}},
{"id":"west-gate","for":["cartographer","reviewer"],"text":"The far west chamber has a raised stone floor in low steps with rims, and an ornate frame with a dark niche in its west wall. The data has no walkable floor behind it, no door and no zone marker. Draw it as the wall of the chamber.","applies_to":{"box":[94,256,111,270]}}]
json.dump(h,open(p,"w"),indent=1)
p="out/report.md";s=open(p).read()
i=s.index("- The far west chamber");j=s.index("- The wall lines keep")
s=s[:i]+"- The niche in the east hall's east wall is probably a closed gate to elsewhere, since a `zone` marker lies behind it (`east-gate`). The brief lists no exit there. The frame in the far west chamber has no such marker (`west-gate`).\n"+s[j:]
open(p,"w").write(s)
