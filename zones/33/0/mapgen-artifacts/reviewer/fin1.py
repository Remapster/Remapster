p='out/review-delta.json'
import json; d=json.load(open(p))
d['summary']="Apollyon now has its name at both ways in, each with a leader that ends in the right water, so no medium finding is left for a role. Nothing else on the map changed. What stays open are four blemishes for compose."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F006","status":"fixed","why":"Both names stand on the paper beside their bays, clear of shores and grid lines, with the dot well inside the water and no arrow. The east dot is 23 px east of the listed point, in the same water; the point is not exact and lies close to the shore, so that is fine. The second line svgq leaders counts on each is the edge of the water wash under the shore, which N-11 allows."},
{"id":"F001","status":"open","why":"Not changed: the tint on the way to Temenos still stops at y 447 in a straight, full edge."},
{"id":"F003","status":"open","why":"Not changed: the light gate floor still meets the half-faded floor-7 in a straight step at y 1441."},
{"id":"F004","status":"open","why":"Not changed: small pale corners between tint and shore line still show when zoomed in, for example along the neck in H-4."},
{"id":"F005","status":"open","why":"Not changed: the ramp lines at (508,1256) still end square at full width."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
i=s.index("All 76 cells"); j=s.index("## Routes")
s="# Review r1 of 33/0, Al'Taieu (regeneration ticket)\n\nr0 looked at all 76 cells; r1 looked again at the 15 that changed, lie next to a change or have an open finding. The remark closed-basin-pale-shore is followed: wall-30 to wall-34 come out pale and the five mouths are open. F006, the missing names of the two ways to Apollyon, is fixed. Four findings stay open, all for compose (F001 medium; F003, F004, F005 low); F002 is accepted.\n\n"+s[j:]
r("all ways open, but no exit has a name. Raised: Apollyon at (570,731).","all ways open. Walked again in r1: Apollyon is named at the bay in D-6 (F006, fixed).")
r("the same. Raised: Apollyon at (1461,730).","all ways open. Walked again in r1: Apollyon is named at the bay in L-6 (F006, fixed).")
r("## Unsure of\n","- **leaders**, 2 that cross two lines: the shore and the edge of the water wash right under it. N-11 allows edges of water.\n\n## Unsure of\n")
r("allowed no arrow","allowed no arrow") if "allowed no arrow" in s else None
r("The points are set by hand.","The points are set by hand; the east dot stands 23 px east of its point, away from the shore.")
s=s.replace("no arrow.\n\n- **leaders**","no arrow.\n- **leaders**")
open(p,'w').write(s)
