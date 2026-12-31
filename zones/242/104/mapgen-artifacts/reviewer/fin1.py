import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({'H-14':'bottom of the ring unchanged, clean','I-14':'bottom of the ring unchanged, clean'})
d['summary']="The southern stairs now read as going down below the ring, and the balcony, the statues and the way out are put right. One thing is left, for compose: the stairs up into the chamber are still missing from the finished map."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"The shadow lies on the stairs now, stronger to the west where they are lowest. The ring and the landing, which lie level, have none, and no seam shows where floor-6 and floor-16 meet."},
{"id":"F002","status":"fixed","why":"wall-14 ends at 698,1554 with the map's own floor, and the ring's pale edge runs on from there. That this side does not fade to nothing is right, as it is also the edge of the ring."},
{"id":"F003","status":"open","why":"map.svg still has no stairs-chamber, and the well at H-4 shows no treads. decor.svg has them; this is for compose."},
{"id":"F004","status":"fixed","why":"The balcony is an outline with the chamber's floor colour in it. The telescope stand was changed the same way; it touches the west stair, which it joins in the data."},
{"id":"F005","status":"fixed","why":"The feathered statue stands clear of both edges of its arm, and so does the star after its move."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0, map","# Review r1, map")
r("All 80 cells were looked at. Five findings: two medium (one for the cartographer, one for compose), three low.","r0 looked at all 80 cells, r1 at the 53 that changed or lie next to a change. Of the five findings of r0, F001, F002, F004 and F005 are fixed. F003 is open, for compose. Nothing new.")
r("Raised: the shadow lies on the ring, which is higher; one side of the way does not fade.","Walked again in r1: the shadow now lies on the stairs, below the ring (F001), and the dark wall ends with the map's own floor (F002).")
r("Raised: the stairs do not show in the open well.","Raised in r0 and still so in r1: the stairs do not show in the open well (F003).")
r("Raised: the balcony is filled as if it were no floor.","Walked again in r1: the balcony now shows as floor (F004).")
r("- Why the shadow falls on the ring: that floor-6 is on level 1 is a guess, the heights are measured.\n","")
open(p,'w').write(s)
