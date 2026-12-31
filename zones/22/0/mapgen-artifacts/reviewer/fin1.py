import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both findings of the last review are fixed: the way out to Pso'Xja has its name, and the rock wall-28 looks like a rock. Nothing else changed on the map, and nothing new is raised. The map is sound."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F003","status":"fixed","why":"Pso'Xja stands beside the exit at (1023, 1152), small and pale, with no arrow and no leader. It lies on the lobe's floor, not on the paper I had named: the decorator is right that the gap there is too narrow. The picture at zoom 8 shows it clear of every wall, about 9 px from the east edge. It is no duplicate of F001: that one is about the rocks, and only its box is so wide that it takes in this spot."},
{"id":"F004","status":"fixed","why":"wall-28 is now a rounded, uneven outline of the same size at the same place, with bare paper inside, and reads as a rock like those beside it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0 of","# Review r1 of")
a=s.index("All seven changed"); b=s.index("## Routes")
s=s[:a]+"Both findings of r0 are fixed: Pso'Xja has its name (F003), and the rock wall-28 no longer looks like a box (F004). Nothing new is raised and no finding is open. All seven changed remarks were found followed in r0; what changed since touches none of them.\n\n"+s[b:]
r("people walk round the rocks. Raised: wall-28.","people walk round the rocks. wall-28, raised in r0, now reads as a rock.")
r("open. Raised: the way out to Pso'Xja in H-9 has no name.","open. The way out to Pso'Xja in H-9 now has its name (walked again in r1).")
r("If people only arrive there, the finding falls.","If people only arrive there, the name should go again.")
r("as the remark spire-no-exit-arrow asks.","as the remark spire-no-exit-arrow asks. For Pso'Xja the tool prints 0 px of clearance to the wall; the picture shows about 9 px at the nearest place.")
open(p,'w').write(s)
