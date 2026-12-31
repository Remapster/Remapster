import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ruin's eastern wall is open now at its doorway and at its break, and nothing else changed. No finding is open. What one sees in the western hole, and whether the ruin's open door ever shuts, are questions for the editors."
d['new']=[]; d['remarks']={}
d['changes']=[{"id":"F001","status":"fixed","why":"wall-35 ends at (982,1465) and wall-37 runs from (982,1473) to the break at (982,1507); on the finished map about 5 px of clear floor stay at the doorway, and the short stub south of the break is left out, which W-08 allows"}]
json.dump(d,open(p,'w'),indent=1)
r='out/report.md'; s=open(r).read()
a,b=s.split('## Routes',1)
s="# Review r1 of map 38/104 (Apollyon)\n\nThe 9 cells round the change were looked at again; the other lines stand from r0. F001 is fixed and there is no new finding.\n\n## Routes"+b
s=s.replace("Raised: `wall-35` reads as closed where people can walk through.","Walked again in r1: the doorway in the ruin's eastern wall and the break south of it read as open (F001, raised in r0, fixed).")
s=s.replace("- That people can pass the doorway in `wall-35` is read","- That people can pass the doorway between `wall-35` and `wall-37` is read")
s=s.replace("too coarse to show a gap of this size.","too coarse to show a gap of this size. Whether the door ever shuts in the game is not known. It is drawn 8 px wide where the real one is about 4, so that it can be seen.")
open(r,'w').write(s)
