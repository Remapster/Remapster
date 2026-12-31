import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The shelf at the west wall of the tunnel now has its ledge, and nothing else changed. The map reads well from Cape Teriggan to the hall, and no finding is open."
d["new"]=[]
d["changes"]=[{"id":"F001","status":"fixed","why":"ledge-t125e8 starts on wall-1, follows the top of the drop and tapers out at (814, 1256), where the drop is about half a yalm; its shadow lies on the low side."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0,","# Review r1,")
r("All 53 cells looked at. One finding, medium, for the cartographer: the rock shelf at the west wall of the tunnel (F-9/d4, F-10/d1) has no ledge.","r1: the 10 cells round the change looked at. F001 is fixed: the rock shelf at the west wall of the tunnel (F-9, F-10) has its ledge, ledge-t125e8. No new finding, none open. In r0 all 53 cells were looked at.")
r("Raised: the shelf in F-9 without its ledge.","Raised in r0 and fixed in r1: the shelf in F-9 without its ledge.")
r("- Passage to map","- Tunnel floor to the shelf in F-9 and F-10 (r1): up from the south, past the open end of ledge-t125e8, no arrow needed.\n- Passage to map")
r("- drops did not list the shelf in F-9, because wall-1 runs within 2 yalm of its edge. The height map and the 3D view show the edge.","- lint, new in r1: a gap of 30 px between the end of ledge-t125e8 and wall-1. It is the way up onto the shelf and stays open.\n- drops did not list the shelf in F-9 in r0, because wall-1 runs within 2 yalm of its edge. The height map and the 3D view show the edge.")
open(p,'w').write(s)
